CREATE TABLE IF NOT EXISTS sales (
    id INTEGER PRIMARY KEY,
    order_number VARCHAR(32) NOT NULL UNIQUE,
    order_date DATE NOT NULL,
    product VARCHAR(120) NOT NULL,
    category VARCHAR(80) NOT NULL,
    region VARCHAR(80) NOT NULL,
    country VARCHAR(80) NOT NULL,
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    unit_price DECIMAL(12,2) NOT NULL CHECK (unit_price >= 0),
    customer_type VARCHAR(30) NOT NULL,
    channel VARCHAR(40) NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);
