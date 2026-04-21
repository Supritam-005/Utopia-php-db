<?php
require 'vendor/autoload.php';

use Utopia\Database\Database;
use Utopia\Database\Adapter\MariaDB;

$adapter = new (
    new PDO('mysql:host=localhost;dbname=test', 'root', '')
);

$db = new ($adapter);