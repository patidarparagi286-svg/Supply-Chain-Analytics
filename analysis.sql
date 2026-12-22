SELECT
    COUNT(DISTINCT "Order Id") AS total_orders,
    COUNT("Order Item Id") AS total_order_items,

    COUNT(DISTINCT CASE
        WHEN "Delivery Performance" = 'Delayed'
        THEN "Order Id"
    END) AS delayed_orders,

    COUNT(DISTINCT CASE
        WHEN "Delivery Performance" = 'Early'
        THEN "Order Id"
    END) AS early_orders,

    COUNT(DISTINCT CASE
        WHEN "Delivery Performance" = 'On Time'
        THEN "Order Id"
    END) AS on_time_orders,

    COUNT(DISTINCT CASE
        WHEN "Delivery Performance" = 'Canceled'
        THEN "Order Id"
    END) AS canceled_orders

FROM supply_chain;


SELECT
    "Shipping Mode",

    COUNT(DISTINCT "Order Id") AS total_orders,

    COUNT(DISTINCT CASE
        WHEN "Delivery Performance" = 'Delayed'
        THEN "Order Id"
    END) AS delayed_orders,

    ROUND(
        100.0 * COUNT(DISTINCT CASE
            WHEN "Delivery Performance" = 'Delayed'
            THEN "Order Id"
        END)
        /
        COUNT(DISTINCT CASE
            WHEN "Delivery Performance" != 'Canceled'
            THEN "Order Id"
        END),
        2
    ) AS delay_percentage

FROM supply_chain

GROUP BY "Shipping Mode"
ORDER BY delay_percentage DESC;


SELECT
    "Order Region",

    COUNT(DISTINCT "Order Id") AS total_orders,

    COUNT(DISTINCT CASE
        WHEN "Delivery Performance" = 'Delayed'
        THEN "Order Id"
    END) AS delayed_orders,

    ROUND(
        100.0 * COUNT(DISTINCT CASE
            WHEN "Delivery Performance" = 'Delayed'
            THEN "Order Id"
        END)
        /
        COUNT(DISTINCT CASE
            WHEN "Delivery Performance" != 'Canceled'
            THEN "Order Id"
        END),
        2
    ) AS delay_percentage

FROM supply_chain

GROUP BY "Order Region"
ORDER BY delay_percentage DESC;


SELECT
    strftime('%Y-%m', "order date (DateOrders)") AS order_month,

    COUNT(DISTINCT "Order Id") AS total_orders,

    COUNT(DISTINCT CASE
        WHEN "Delivery Performance" = 'Delayed'
        THEN "Order Id"
    END) AS delayed_orders,

    ROUND(
        100.0 * COUNT(DISTINCT CASE
            WHEN "Delivery Performance" = 'Delayed'
            THEN "Order Id"
        END)
        /
        COUNT(DISTINCT CASE
            WHEN "Delivery Performance" != 'Canceled'
            THEN "Order Id"
        END),
        2
    ) AS delay_percentage

FROM supply_chain

GROUP BY order_month
ORDER BY order_month;


WITH order_level AS (
    SELECT DISTINCT
        "Order Id",
        "Shipping Mode",
        "Delivery Performance",
        "Days for shipping (real)" AS actual_days,
        "Days for shipment (scheduled)" AS scheduled_days
    FROM supply_chain
)

SELECT
    "Shipping Mode",

    COUNT(*) AS total_orders,

    SUM(CASE WHEN "Delivery Performance" = 'Delayed'
        THEN 1 ELSE 0 END) AS delayed_orders,

    SUM(CASE WHEN "Delivery Performance" = 'Early'
        THEN 1 ELSE 0 END) AS early_orders,

    SUM(CASE WHEN "Delivery Performance" = 'On Time'
        THEN 1 ELSE 0 END) AS on_time_orders,

    SUM(CASE WHEN "Delivery Performance" = 'Canceled'
        THEN 1 ELSE 0 END) AS canceled_orders,

    ROUND(AVG(scheduled_days), 2) AS avg_scheduled_days,
    ROUND(AVG(actual_days), 2) AS avg_actual_days

FROM order_level
GROUP BY "Shipping Mode"
ORDER BY "Shipping Mode";


SELECT
    "Shipping Mode",
    "Shipping Delay",
    COUNT(DISTINCT "Order Id") AS total_orders

FROM supply_chain

WHERE "Delivery Performance" != 'Canceled'

GROUP BY
    "Shipping Mode",
    "Shipping Delay"

ORDER BY
    "Shipping Mode",
    "Shipping Delay";