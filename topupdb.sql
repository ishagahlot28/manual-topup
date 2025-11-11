-- MySQL export for TopupOrder table
CREATE TABLE `orders_topuporder` (
  `id` int NOT NULL AUTO_INCREMENT,
  `game_uid` varchar(128) NOT NULL,
  `amount` decimal(10,2) NOT NULL,
  `payment_utr` varchar(128) DEFAULT NULL,
  `payment_screenshot` varchar(100) DEFAULT NULL,
  `status` varchar(16) NOT NULL DEFAULT 'PENDING',
  `created_at` datetime NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
