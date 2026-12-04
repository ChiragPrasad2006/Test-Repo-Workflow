use sql_assignment_3;

select count(*) as active_status
from projects
where Status = 'Active';
