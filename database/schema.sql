-- WanderSquad Database Schema
-- Run: mysql -u root -p < database/schema.sql

CREATE DATABASE IF NOT EXISTS wandersquad_db
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE wandersquad_db;

-- Django will generate tables via migrations.
-- This file is for manual reference / fresh setup without migrations.

CREATE TABLE IF NOT EXISTS users_user (
    id            BIGINT       AUTO_INCREMENT PRIMARY KEY,
    password      VARCHAR(128) NOT NULL,
    last_login    DATETIME(6)  NULL,
    is_superuser  TINYINT(1)   NOT NULL DEFAULT 0,
    username      VARCHAR(150) NOT NULL UNIQUE,
    first_name    VARCHAR(150) NOT NULL DEFAULT '',
    last_name     VARCHAR(150) NOT NULL DEFAULT '',
    is_staff      TINYINT(1)   NOT NULL DEFAULT 0,
    is_active     TINYINT(1)   NOT NULL DEFAULT 1,
    date_joined   DATETIME(6)  NOT NULL,
    email         VARCHAR(254) NOT NULL UNIQUE,
    phone         VARCHAR(15)  NOT NULL DEFAULT '',
    bio           LONGTEXT     NOT NULL DEFAULT '',
    avatar        VARCHAR(100) NULL,
    travel_type   VARCHAR(20)  NOT NULL DEFAULT '',
    location      VARCHAR(100) NOT NULL DEFAULT '',
    created_at    DATETIME(6)  NOT NULL
);

CREATE TABLE IF NOT EXISTS groups_travelgroup (
    id          BIGINT       AUTO_INCREMENT PRIMARY KEY,
    name        VARCHAR(120) NOT NULL,
    description LONGTEXT     NOT NULL,
    group_type  VARCHAR(20)  NOT NULL DEFAULT 'other',
    destination VARCHAR(200) NOT NULL,
    departure   DATE         NOT NULL,
    return_date DATE         NOT NULL,
    max_members INT UNSIGNED NOT NULL DEFAULT 20,
    is_private  TINYINT(1)   NOT NULL DEFAULT 0,
    cover_image VARCHAR(100) NULL,
    created_by_id BIGINT     NOT NULL,
    created_at  DATETIME(6)  NOT NULL,
    FOREIGN KEY (created_by_id) REFERENCES users_user(id)
);

CREATE TABLE IF NOT EXISTS groups_groupmembership (
    id         BIGINT      AUTO_INCREMENT PRIMARY KEY,
    status     VARCHAR(10) NOT NULL DEFAULT 'pending',
    joined_at  DATETIME(6) NOT NULL,
    updated_at DATETIME(6) NOT NULL,
    group_id   BIGINT      NOT NULL,
    user_id    BIGINT      NOT NULL,
    UNIQUE KEY unique_membership (group_id, user_id),
    FOREIGN KEY (group_id) REFERENCES groups_travelgroup(id),
    FOREIGN KEY (user_id)  REFERENCES users_user(id)
);

CREATE TABLE IF NOT EXISTS chat_chatmessage (
    id       BIGINT     AUTO_INCREMENT PRIMARY KEY,
    message  LONGTEXT   NOT NULL,
    sent_at  DATETIME(6) NOT NULL,
    group_id BIGINT     NOT NULL,
    user_id  BIGINT     NOT NULL,
    FOREIGN KEY (group_id) REFERENCES groups_travelgroup(id),
    FOREIGN KEY (user_id)  REFERENCES users_user(id)
);
