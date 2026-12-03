# Each customer's second order

**Source:** SQL question from a Swiggy Data Analyst interview (shared on LinkedIn). Not a LeetCode problem.

## Question

Given a `swiggy_orders` table, return every customer's **second order** with `customer_id`, `order_id`, `order_time` and `amount`.

Rules:
- Customers with only one order should not appear.
- If two orders have exactly the same `order_time`, the one with the smaller `order_id` counts as earlier.
- Sort the result by `customer_id`.

| Column | Type |
|---|---|
| order_id | int (primary key) |
| customer_id | int |
| order_time | datetime |
| amount | int |

## Test data

```sql
CREATE TABLE swiggy_orders (
  order_id INT PRIMARY KEY,
  customer_id INT,
  order_time DATETIME,
  amount INT
);

INSERT INTO swiggy_orders VALUES
  (1, 101, '2026-01-05 12:10:00', 250),
  (2, 102, '2026-01-05 13:00:00', 400),
  (3, 101, '2026-01-08 19:30:00', 180),
  (4, 103, '2026-01-09 20:15:00', 520),
  (5, 101, '2026-01-12 13:45:00', 300),
  (6, 104, '2026-01-14 21:00:00', 150),
  (7, 104, '2026-01-14 21:00:00', 220),
  (8, 102, '2026-01-20 12:30:00', 350),
  (9, 105, '2026-01-22 19:00:00', 600),
  (10, 104, '2026-01-25 20:00:00', 275);
```

Expected output:

| customer_id | order_id | order_time | amount |
|---|---|---|---|
| 101 | 3 | 2026-01-08 19:30:00 | 180 |
| 102 | 8 | 2026-01-20 12:30:00 | 350 |
| 104 | 7 | 2026-01-14 21:00:00 | 220 |

- 103 and 105 have only one order, so they don't appear.
- 104's first two orders have the same time. `order_id` breaks the tie, so order 7 is the second one.

## Solution (MySQL)

```sql
with table_1 as(
select *,
count(*) over (partition by customer_id) as total_orders,
dense_rank() over (partition by customer_id order by order_time, order_id) as rank_by_orders
from swiggy_orders)

select customer_id, order_id, order_time, amount from table_1
where
total_orders > 1
and
rank_by_orders = 2
order by customer_id
```

## How it works

1. **Rank each customer's orders:** `PARTITION BY customer_id` restarts the numbering for every customer, and `ORDER BY order_time, order_id` puts the orders in time order.
2. **The tie trap:** with `ORDER BY order_time` alone, customer 104's two orders at 21:00 both got rank 1, so the query picked order 10 instead of order 7. Adding `order_id` as a tie-breaker fixed it. Since `order_id` is unique, no two rows can tie anymore, so `DENSE_RANK` here gives the same result as `ROW_NUMBER`.
3. **Count orders:** `COUNT(*) OVER (PARTITION BY customer_id)` adds each customer's total orders to every row while keeping all rows.
4. **Filter:** keep rank 2 from customers with more than one order, sorted by `customer_id`.
