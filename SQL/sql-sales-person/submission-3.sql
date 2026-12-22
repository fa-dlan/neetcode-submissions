-- Write your query below
select distinct name 
from sales_person natural left join orders
where sales_id not in (
    select sales_id 
    from orders natural join company
    where name = 'CRIMSON'
);