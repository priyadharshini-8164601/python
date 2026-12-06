
CREATE DATABASE OrderServiceDB;
GO

USE OrderServiceDB;
GO

CREATE TABLE Inventory (
    product_id INT PRIMARY KEY,
    product_name VARCHAR(100),
    stock INT NOT NULL CHECK (stock >= 0),
    price DECIMAL(10,2)
);
GO

CREATE TABLE Orders (
    order_id INT IDENTITY(1,1) PRIMARY KEY,
    customer_name VARCHAR(100) NOT NULL,
    product_id INT NOT NULL,
    quantity INT NOT NULL,
    total_amount DECIMAL(10,2),
    status VARCHAR(30) DEFAULT 'PENDING',
    order_date DATETIME DEFAULT GETDATE(),

    FOREIGN KEY (product_id)
    REFERENCES Inventory(product_id),

    CHECK (quantity > 0)
);
GO

INSERT INTO Inventory VALUES
(101, 'Laptop', 50, 50000),
(102, 'Mouse', 100, 500),
(103, 'Keyboard', 75, 1200),
(104, 'Monitor', 30, 12000);
GO

-- Stored Procedure
CREATE PROCEDURE usp_PlaceOrder
    @customer_name VARCHAR(100),
    @product_id INT,
    @quantity INT
AS
BEGIN
    SET NOCOUNT ON;

    BEGIN TRY
        BEGIN TRANSACTION;

        DECLARE @price DECIMAL(10,2);

        SELECT @price = price
        FROM Inventory
        WHERE product_id = @product_id;

        IF @price IS NULL
            THROW 50001, 'Product not found', 1;

        UPDATE Inventory
        SET stock = stock - @quantity
        WHERE product_id = @product_id
          AND stock >= @quantity;

        IF @@ROWCOUNT = 0
            THROW 50002, 'Insufficient stock', 1;

        INSERT INTO Orders
        (customer_name, product_id, quantity, total_amount, status)
        VALUES
        (@customer_name, @product_id, @quantity,
         @price * @quantity, 'CONFIRMED');

        COMMIT TRANSACTION;
    END TRY

    BEGIN CATCH
        IF @@TRANCOUNT > 0
            ROLLBACK TRANSACTION;

        THROW;
    END CATCH
END;
GO

-- View
CREATE VIEW vw_order_summary
AS
SELECT
    o.order_id,
    o.customer_name,
    i.product_name,
    o.quantity,
    o.total_amount,
    o.status,
    o.order_date
FROM Orders o
JOIN Inventory i
ON o.product_id = i.product_id;
GO
