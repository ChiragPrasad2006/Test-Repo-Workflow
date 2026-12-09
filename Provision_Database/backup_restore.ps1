$env:path = "D:\postgre\bin;$env:path"
$backup = Join-Path $PSScriptRoot 'pacewisdom_db.backup'

pg_dump -h 127.0.0.1 -p 5432 -U postgres -F c -f $backup pacewisdom_db
if ($LASTEXITCODE -ne 0) { throw 'Backup failed.' }

createdb -h 127.0.0.1 -p 5432 -U postgres pacewisdom_db_restored
if ($LASTEXITCODE -ne 0) { throw 'Creating the restore database failed.' }

pg_restore -h 127.0.0.1 -p 5432 -U postgres -d pacewisdom_db_restored --no-owner $backup
if ($LASTEXITCODE -ne 0) { throw 'Restore failed.' }
