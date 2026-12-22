cat << 'EOF' > day01_ex00.sql
select id as object_id, pizza_name as object_name from menu
union all
select id, name from person
order by object_id, object_name;
EOF




cat << 'EOF' > day01_ex01.sql
SELECT object_name
FROM (
    SELECT name AS object_name, 1 AS sort_order
    FROM person
    UNION ALL
    SELECT pizza_name AS object_name, 2 AS sort_order
    FROM menu
) AS combined
ORDER BY sort_order, object_name;
EOF




cat << 'EOF' > day01_ex02.sql
select pizza_name from menu
union
select pizza_name from menu
 order by pizza_name desc ;
EOF

cat << 'EOF' > day01_ex03.sql
select order_date as action_date, person_id from person_order
intersect
select visit_date as action_date, person_id from person_visits
order by action_date asc, person_id desc;
EOF
cat << 'EOF' > day01_ex04.sql
select person_id from person_order
where order_date = '2022-01-07'
except all
select person_id from person_visits
where visit_date = '2022-01-07';
EOF
cat << 'EOF' > day01_ex05.sql
select a.id as "person.id",
a.name, a.age, a.gender,
a.address, b.id as "pizzeria.id", b.name, b.rating
from person as a
cross join pizzeria as b order by a.id, b.id ;
EOF
cat << 'EOF' > day01_ex06.sql
select order_date as action_date, (select name from person where person.id = person_order.person_id ) as person_name from person_order
intersect
select visit_date as action_date, (select name from person where person.id = person_visits.person_id ) as person_name from person_visits
order by action_date asc, person_name desc;
EOF
cat << 'EOF' > day01_ex07.sql
select order_date, ( select name || ' (age:'||age||')'
from person
where person_order.person_id = person.id )
as person_information from person_order
order by order_date asc, person_information asc;
EOF
cat << 'EOF' > day01_ex08.sql
select order_date, name || ' (age:'||age||')'
as person_information
from (select id as person_id, name, age from person)
natural join person_order
order by order_date asc, person_information asc;
EOF
cat << 'EOF' > day01_ex09.sql
select * from pizzeria
where id not in
(select pizzeria_id from
person_visits group by pizzeria_id);

SELECT * from pizzeria where not exists
(select 1 from person_visits where pizzeria.id = person_visits.pizzeria_id);
EOF
cat << 'EOF' > day01_ex10.sql
SELECT
    person.name AS person_name,
    menu.pizza_name AS pizza_name,
    pizzeria.name AS pizzeria_name
FROM person
JOIN person_order
    ON person.id = person_order.person_id
JOIN menu
    ON person_order.menu_id = menu.id
JOIN pizzeria
    ON menu.pizzeria_id = pizzeria.id
ORDER BY
    person_name ASC,
    pizza_name ASC,
    pizzeria_name ASC;
EOF