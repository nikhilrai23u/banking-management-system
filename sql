CREATE DATABASE bankdb;

USE bankdb;

CREATE TABLE accounts (
    account_no INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100),
    phone VARCHAR(15),
    balance DECIMAL(10,2)
);

CREATE TABLE transactions (
    trans_id INT PRIMARY KEY AUTO_INCREMENT,
    account_no INT,
    trans_type VARCHAR(20),
    amount DECIMAL(10,2),
    trans_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (account_no)
    REFERENCES accounts(account_no)
);