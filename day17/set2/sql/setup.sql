
CREATE DATABASE BankTransferDB;
GO

USE BankTransferDB;
GO

CREATE TABLE Accounts (
    account_id INT PRIMARY KEY,
    account_holder VARCHAR(100),
    balance DECIMAL(12,2) NOT NULL
        CHECK (balance >= 0)
);
GO

CREATE TABLE TransferHistory (
    transfer_id INT IDENTITY(1,1) PRIMARY KEY,
    from_account INT,
    to_account INT,
    amount DECIMAL(12,2),
    transfer_date DATETIME DEFAULT GETDATE(),

    FOREIGN KEY (from_account)
        REFERENCES Accounts(account_id),

    FOREIGN KEY (to_account)
        REFERENCES Accounts(account_id),

    CHECK (amount > 0)
);
GO

INSERT INTO Accounts VALUES
(101, 'Priya', 10000),
(102, 'Arun', 5000),
(103, 'Kumar', 8000),
(104, 'Divya', 12000);
GO


-- STORED PROCEDURE WITH OUTPUT PARAMETERS

CREATE PROCEDURE usp_TransferFunds
    @from_account INT,
    @to_account INT,
    @amount DECIMAL(12,2),
    @status INT OUTPUT,
    @message VARCHAR(200) OUTPUT
AS
BEGIN
    SET NOCOUNT ON;

    BEGIN TRY

        BEGIN TRANSACTION;

        IF @amount <= 0 OR @from_account = @to_account
            THROW 50001, 'Invalid transfer details', 1;

        -- Debit
        UPDATE Accounts
        SET balance = balance - @amount
        WHERE account_id = @from_account
          AND balance >= @amount;

        IF @@ROWCOUNT = 0
            THROW 50002, 'Insufficient balance or invalid source account', 1;

        -- Credit
        UPDATE Accounts
        SET balance = balance + @amount
        WHERE account_id = @to_account;

        IF @@ROWCOUNT = 0
            THROW 50003, 'Destination account not found', 1;

        -- Record transfer
        INSERT INTO TransferHistory
        (from_account, to_account, amount)
        VALUES
        (@from_account, @to_account, @amount);

        COMMIT TRANSACTION;

        SET @status = 1;
        SET @message = 'Transfer successful';

    END TRY

    BEGIN CATCH

        IF @@TRANCOUNT > 0
            ROLLBACK TRANSACTION;

        SET @status = -1;
        SET @message = ERROR_MESSAGE();

    END CATCH
END;
GO
