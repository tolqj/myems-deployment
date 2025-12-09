-- MyEMS 示例数据初始化脚本
-- 用于快速配置系统基础数据

USE myems_system_db;

-- 1. 添加能源分类
INSERT INTO tbl_energy_categories (id, name, uuid, unit_of_measure, kgce, kgco2e) VALUES
(1, '电', 'b48209f8-2c78-4881-b014-d4a92c72f5f8', 'kWh', 0.1229, 0.8825),
(2, '自来水', '7a52163b-05c1-42a9-9c45-cb23d3c51ff9', 'm³', 0.0857, 0.9100),
(3, '天然气', '909394fb-f945-4011-aef5-7d94f2e08c8f', 'm³', 1.3300, 2.1622),
(4, '冷', '3fff2cfb-f755-44c8-a919-6135205a8573', 'kWh', 0.0340, 0.2400),
(5, '热', '41192ea7-d3b2-4e8c-93ee-eeb7d8554fb3', 'kJ', 0.0341, 0.0000)
ON DUPLICATE KEY UPDATE name=VALUES(name);

-- 2. 添加成本中心
INSERT INTO tbl_cost_centers (id, name, uuid, external_id) VALUES
(1, '默认成本中心', '70a35c32-bb9c-44d0-9f8f-6f8afd65c2b6', NULL)
ON DUPLICATE KEY UPDATE name=VALUES(name);

-- 3. 添加时区
INSERT INTO tbl_timezones (id, name, description, utc_offset) VALUES
(1, '北京时间', 'UTC+08:00', '+08:00')
ON DUPLICATE KEY UPDATE name=VALUES(name);

-- 4. 添加联系人
INSERT INTO tbl_contacts (id, name, uuid, email, phone, description) VALUES
(1, '系统管理员', 'baa903f5-ef1c-4b6f-a06f-24b0b6c5d5a6', 'admin@myems.io', '13800138000', '系统默认管理员')
ON DUPLICATE KEY UPDATE name=VALUES(name);

-- 5. 添加工作日历
INSERT INTO tbl_working_calendars (id, name, uuid, description) VALUES
(1, '默认工作日历', '3afbb620-6e1e-4b20-ac51-175fc9879f4a', '周一至周五工作')
ON DUPLICATE KEY UPDATE name=VALUES(name);

-- 6. 更新默认空间信息
UPDATE tbl_spaces SET 
    name = '示例建筑',
    description = 'MyEMS示例建筑',
    area = 10000.00,
    timezone_id = 1,
    contact_id = 1,
    cost_center_id = 1
WHERE id = 1;

-- 7. 添加子空间(楼层)
INSERT INTO tbl_spaces (id, name, uuid, parent_space_id, area, timezone_id, contact_id, cost_center_id, description) VALUES
(2, '一楼', '7e9b8e1a-3c6d-4f5e-b2a1-9d8c7e6f5a4b', 1, 2500.00, 1, 1, 1, '一楼办公区'),
(3, '二楼', '8f0c9f2b-4d7e-5a6f-c3b2-ae9d8f7g6b5c', 1, 2500.00, 1, 1, 1, '二楼生产区'),
(4, '三楼', '9g1d0g3c-5e8f-6b7g-d4c3-bf0e9g8h7c6d', 1, 2500.00, 1, 1, 1, '三楼研发区'),
(5, '四楼', 'ah2e1h4d-6f9g-7c8h-e5d4-cg1f0h9i8d7e', 1, 2500.00, 1, 1, 1, '四楼会议区')
ON DUPLICATE KEY UPDATE name=VALUES(name);

-- 8. 添加租户
INSERT INTO tbl_tenants (id, name, uuid, buildings, floors, rooms, area, lease_start_datetime_utc, lease_end_datetime_utc, is_input_counted, is_key_tenant, cost_center_id, description) VALUES
(1, '示例租户', 'c1d2e3f4-5a6b-7c8d-9e0f-1a2b3c4d5e6f', '示例建筑', '1-4层', '101-405', 10000.00, '2024-01-01 00:00:00', '2025-12-31 23:59:59', 1, 1, 1, '系统示例租户')
ON DUPLICATE KEY UPDATE name=VALUES(name);

-- 9. 添加商店
INSERT INTO tbl_stores (id, name, uuid, address, latitude, longitude, area, store_type_id, is_input_counted, cost_center_id, contact_id, description) VALUES
(1, '示例商店', 'd2e3f4g5-6b7c-8d9e-0f1a-2b3c4d5e6f7g', '北京市朝阳区', 39.9042, 116.4074, 500.00, 1, 1, 1, 1, '系统示例商店')
ON DUPLICATE KEY UPDATE name=VALUES(name);

-- 10. 添加商店类型
INSERT INTO tbl_store_types (id, name, uuid, description, simplified_code) VALUES
(1, '零售店', 'e3f4g5h6-7c8d-9e0f-1a2b-3c4d5e6f7g8h', '零售商店', 'RETAIL')
ON DUPLICATE KEY UPDATE name=VALUES(name);

SELECT '✓ 基础数据初始化完成!' as Status;
SELECT '能源分类数量:', COUNT(*) FROM tbl_energy_categories;
SELECT '空间数量:', COUNT(*) FROM tbl_spaces;
SELECT '成本中心数量:', COUNT(*) FROM tbl_cost_centers;
SELECT '联系人数量:', COUNT(*) FROM tbl_contacts;
