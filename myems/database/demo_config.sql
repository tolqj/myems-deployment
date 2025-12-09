-- MyEMS 模拟数据生成脚本
-- 用于快速生成演示数据

USE myems_system_db;

-- 1. 创建数据源
INSERT INTO tbl_data_sources (id, name, uuid, gateway_id, protocol, connection) VALUES
(1, '模拟数据源', 'a1b2c3d4-e5f6-7890-abcd-ef1234567890', NULL, 'virtual', '{"description": "Virtual Data Source for Demo"}')
ON DUPLICATE KEY UPDATE name=VALUES(name);

-- 2. 创建数据点(电表读数)
INSERT INTO tbl_points (id, name, data_source_id, object_type, units, low_limit, high_limit, ratio, is_trend, is_virtual, address, description) VALUES
(1, '电表-一楼', 1, 'ENERGY_VALUE', 'kWh', 0, 999999999, 1.0, 1, 0, '{"register": 1}', '一楼电表累计读数'),
(2, '电表-二楼', 1, 'ENERGY_VALUE', 'kWh', 0, 999999999, 1.0, 1, 0, '{"register": 2}', '二楼电表累计读数'),
(3, '电表-三楼', 1, 'ENERGY_VALUE', 'kWh', 0, 999999999, 1.0, 1, 0, '{"register": 3}', '三楼电表累计读数'),
(4, '水表-一楼', 1, 'ENERGY_VALUE', 'm3', 0, 999999999, 1.0, 1, 0, '{"register": 4}', '一楼水表累计读数'),
(5, '水表-二楼', 1, 'ENERGY_VALUE', 'm3', 0, 999999999, 1.0, 1, 0, '{"register": 5}', '二楼水表累计读数')
ON DUPLICATE KEY UPDATE name=VALUES(name);

-- 3. 创建仪表
INSERT INTO tbl_meters (id, name, uuid, energy_category_id, is_counted, cost_center_id, energy_item_id, master_meter_id, description) VALUES
(1, '一楼电表', 'm1-uuid-1111-2222-333344445555', 1, 1, 1, NULL, NULL, '一楼用电计量'),
(2, '二楼电表', 'm2-uuid-2222-3333-444455556666', 1, 1, 1, NULL, NULL, '二楼用电计量'),
(3, '三楼电表', 'm3-uuid-3333-4444-555566667777', 1, 1, 1, NULL, NULL, '三楼用电计量'),
(4, '一楼水表', 'm4-uuid-4444-5555-666677778888', 2, 1, 1, NULL, NULL, '一楼用水计量'),
(5, '二楼水表', 'm5-uuid-5555-6666-777788889999', 2, 1, 1, NULL, NULL, '二楼用水计量')
ON DUPLICATE KEY UPDATE name=VALUES(name);

-- 4. 仪表与数据点关联
INSERT INTO tbl_meters_points (id, meter_id, point_id, is_output) VALUES
(1, 1, 1, 0),
(2, 2, 2, 0),
(3, 3, 3, 0),
(4, 4, 4, 0),
(5, 5, 5, 0)
ON DUPLICATE KEY UPDATE meter_id=VALUES(meter_id);

-- 5. 空间与仪表关联
INSERT INTO tbl_spaces_meters (id, space_id, meter_id) VALUES
(1, 2, 1),  -- 一楼 - 一楼电表
(2, 3, 2),  -- 二楼 - 二楼电表
(3, 4, 3),  -- 三楼 - 三楼电表
(4, 2, 4),  -- 一楼 - 一楼水表
(5, 3, 5)   -- 二楼 - 二楼水表
ON DUPLICATE KEY UPDATE space_id=VALUES(space_id);

-- 6. 根空间与仪表关联
INSERT INTO tbl_spaces_meters (id, space_id, meter_id) VALUES
(6, 1, 1),
(7, 1, 2),
(8, 1, 3),
(9, 1, 4),
(10, 1, 5)
ON DUPLICATE KEY UPDATE space_id=VALUES(space_id);

SELECT 'System DB configuration complete!' as Status;
