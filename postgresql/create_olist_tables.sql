-- Neon PostgreSQL database configured by DATABASE_URL.
-- Source files are in ../Data_Set and retain the CSV column names.

BEGIN;

CREATE TABLE IF NOT EXISTS customers (
    customer_id                  varchar(32) PRIMARY KEY,
    customer_unique_id           varchar(32) NOT NULL,
    customer_zip_code_prefix     varchar(5),
    customer_city                text,
    customer_state               varchar(2)
);

CREATE TABLE IF NOT EXISTS geolocation (
    geolocation_id               bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    geolocation_zip_code_prefix  varchar(5),
    geolocation_lat              double precision,
    geolocation_lng              double precision,
    geolocation_city             text,
    geolocation_state            varchar(2)
);

CREATE TABLE IF NOT EXISTS sellers (
    seller_id                    varchar(32) PRIMARY KEY,
    seller_zip_code_prefix       varchar(5),
    seller_city                  text,
    seller_state                 varchar(2)
);

CREATE TABLE IF NOT EXISTS product_category_name_translation (
    product_category_name         text PRIMARY KEY,
    product_category_name_english text
);

CREATE TABLE IF NOT EXISTS products (
    product_id                    varchar(32) PRIMARY KEY,
    product_category_name         text,
    product_name_lenght           integer,
    product_description_lenght    integer,
    product_photos_qty            integer,
    product_weight_g              integer,
    product_length_cm             integer,
    product_height_cm             integer,
    product_width_cm              integer
);

CREATE TABLE IF NOT EXISTS orders (
    order_id                       varchar(32) PRIMARY KEY,
    customer_id                    varchar(32) NOT NULL REFERENCES customers(customer_id),
    order_status                   text,
    order_purchase_timestamp       timestamp,
    order_approved_at              timestamp,
    order_delivered_carrier_date   timestamp,
    order_delivered_customer_date  timestamp,
    order_estimated_delivery_date  timestamp
);

CREATE TABLE IF NOT EXISTS order_items (
    order_id             varchar(32) NOT NULL REFERENCES orders(order_id),
    order_item_id        integer NOT NULL,
    product_id           varchar(32) NOT NULL REFERENCES products(product_id),
    seller_id            varchar(32) NOT NULL REFERENCES sellers(seller_id),
    shipping_limit_date  timestamp,
    price                numeric(12, 2),
    freight_value        numeric(12, 2),
    PRIMARY KEY (order_id, order_item_id)
);

CREATE TABLE IF NOT EXISTS order_payments (
    order_id             varchar(32) NOT NULL REFERENCES orders(order_id),
    payment_sequential   integer NOT NULL,
    payment_type         text,
    payment_installments integer,
    payment_value        numeric(12, 2),
    PRIMARY KEY (order_id, payment_sequential)
);

CREATE TABLE IF NOT EXISTS order_reviews (
    review_id                varchar(32) PRIMARY KEY,
    order_id                 varchar(32) NOT NULL REFERENCES orders(order_id),
    review_score             smallint,
    review_comment_title     text,
    review_comment_message   text,
    review_creation_date     timestamp,
    review_answer_timestamp  timestamp
);

CREATE INDEX IF NOT EXISTS idx_customers_zip_code_prefix
    ON customers (customer_zip_code_prefix);
CREATE INDEX IF NOT EXISTS idx_geolocation_zip_code_prefix
    ON geolocation (geolocation_zip_code_prefix);
CREATE INDEX IF NOT EXISTS idx_sellers_zip_code_prefix
    ON sellers (seller_zip_code_prefix);
CREATE INDEX IF NOT EXISTS idx_orders_customer_id
    ON orders (customer_id);
CREATE INDEX IF NOT EXISTS idx_order_items_product_id
    ON order_items (product_id);
CREATE INDEX IF NOT EXISTS idx_order_items_seller_id
    ON order_items (seller_id);
CREATE INDEX IF NOT EXISTS idx_order_reviews_order_id
    ON order_reviews (order_id);

COMMIT;
