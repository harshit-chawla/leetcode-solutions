with table_1 as (
select customer_id, count(*) as total_orders,
round(avg(order_rating),2) as average_rating,
round((count(order_rating)/count(*))*100,2) as count_rating_per_customer,
round((count(case when time(order_timestamp) >= '11:00:00' and time(order_timestamp) <= '14:00:00' then 1
when time(order_timestamp) >= '18:00:00' and time(order_timestamp) <= '21:00:00' then 1
end)/count(*)) * 100,0) as peak_hour_percentage
from restaurant_orders
group by customer_id
)

select customer_id, total_orders, peak_hour_percentage, average_rating from table_1
where 
total_orders >=3
and
peak_hour_percentage >= 60
and
average_rating >= 4
and
count_rating_per_customer >= 50
order by average_rating desc, customer_id desc