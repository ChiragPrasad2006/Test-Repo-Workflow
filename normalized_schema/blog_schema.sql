
create table users (
    user_id integer generated always as identity primary key,
    username varchar(50) not null unique,
    email varchar(255) not null unique,
    created_at timestamp with time zone not null default current_timestamp
);

create table posts (
    post_id integer generated always as identity primary key,
    user_id integer not null references users (user_id),
    title varchar(200) not null,
    body text not null,
    created_at timestamp with time zone not null default current_timestamp,
    updated_at timestamp with time zone not null default current_timestamp
);

create table tags (
    tag_id integer generated always as identity primary key,
    tag_name varchar(50) not null unique
);

create table post_tags (
    post_id integer not null references posts (post_id) on delete cascade,
    tag_id integer not null references tags (tag_id) on delete cascade,
    primary key (post_id, tag_id)
);

create table comments (
    comment_id integer generated always as identity primary key,
    post_id integer not null references posts (post_id) on delete cascade,
    user_id integer not null references users (user_id),
    comment_text text not null,
    created_at timestamp with time zone not null default current_timestamp
);
