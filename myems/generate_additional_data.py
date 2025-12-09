"""
MyEMS 补充演示数据生成脚本
增加设备、租户、商店、虚拟表等数据
"""
import mysql.connector
from datetime import datetime, timedelta
import random

config = {
    'host': '127.0.0.1',
    'user': 'root',
    'password': 'root',
    'charset': 'utf8mb4'
}

def generate_additional_data():
    conn = mysql.connector.connect(**config)
    cursor = conn.cursor()
    
    print("=" * 60)
    print("MyEMS 补充演示数据生成")
    print("=" * 60)
    
    cursor.execute("USE myems_system_db")
    
    # 1. 添加更多空间
    print("\n[1/8] 添加房间...")
    rooms = [
        (6, '101办公室', 'room-101-uuid', 2, 100, 1, 1, 1),
        (7, '102会议室', 'room-102-uuid', 2, 80, 1, 1, 1),
        (8, '201生产车间', 'room-201-uuid', 3, 200, 1, 1, 1),
        (9, '202仓库', 'room-202-uuid', 3, 150, 1, 1, 1),
        (10, '301研发室', 'room-301-uuid', 4, 120, 1, 1, 1),
    ]
    for sid, name, uuid, parent_id, area, tz_id, contact_id, cost_id in rooms:
        cursor.execute("""
            INSERT INTO tbl_spaces (id, name, uuid, parent_space_id, area, timezone_id, is_input_counted, is_output_counted, contact_id, cost_center_id)
            VALUES (%s, %s, %s, %s, %s, %s, 1, 1, %s, %s)
            ON DUPLICATE KEY UPDATE name=VALUES(name)
        """, (sid, name, uuid, parent_id, area, tz_id, contact_id, cost_id))
    print(f"  ✓ 添加 {len(rooms)} 个房间")
    
    # 2. 添加设备
    print("\n[2/8] 添加设备...")
    equipments = [
        (1, '中央空调-1号机组', 'eq-hvac-1-uuid', 1, 1, 1),
        (2, '中央空调-2号机组', 'eq-hvac-2-uuid', 1, 1, 1),
        (3, '生产线-注塑机', 'eq-prod-1-uuid', 1, 1, 1),
        (4, '照明系统-一楼', 'eq-light-1-uuid', 1, 1, 1),
        (5, '电梯系统', 'eq-elevator-uuid', 1, 1, 1),
    ]
    
    for eid, name, uuid, energy_cat_id, is_counted, cost_id in equipments:
        cursor.execute("""
            INSERT INTO tbl_equipments (id, name, uuid, is_input_counted, is_output_counted, cost_center_id, svg_id, camera_url, description)
            VALUES (%s, %s, %s, %s, 0, %s, NULL, NULL, '演示设备')
            ON DUPLICATE KEY UPDATE name=VALUES(name)
        """, (eid, name, uuid, is_counted, cost_id))
    print(f"  ✓ 添加 {len(equipments)} 个设备")
    
    # 设备与仪表关联
    eq_meters = [
        (1, 1, 1), (2, 2, 2), (3, 3, 3), (4, 4, 1), (5, 5, 1)
    ]
    for emid, eq_id, meter_id in eq_meters:
        cursor.execute("""
            INSERT INTO tbl_equipments_meters (id, equipment_id, meter_id, is_output)
            VALUES (%s, %s, %s, 0)
            ON DUPLICATE KEY UPDATE equipment_id=VALUES(equipment_id)
        """, (emid, eq_id, meter_id))
    
    # 3. 添加租户
    print("\n[3/8] 添加租户...")
    
    # 先创建租户类型
    cursor.execute("""
        INSERT INTO tbl_tenant_types (id, name, uuid, description, simplified_code)
        VALUES (1, '办公租户', 'tenant-type-office-uuid', '办公类租户', 'OFFICE'),
               (2, '研发租户', 'tenant-type-rd-uuid', '研发类租户', 'RD')
        ON DUPLICATE KEY UPDATE name=VALUES(name)
    """)
    
    tenants = [
        (1, 'A公司', 'tenant-a-uuid', 1, '示例建筑', '1-2层', '101-202', 2500, '2024-01-01', '2025-12-31', 1, 1, 1),
        (2, 'B公司', 'tenant-b-uuid', 2, '示例建筑', '3层', '301-305', 2500, '2024-01-01', '2025-12-31', 1, 1, 1),
    ]
    for tid, name, uuid, tenant_type_id, buildings, floors, rooms, area, start_date, end_date, is_counted, is_key, cost_id in tenants:
        cursor.execute("""
            INSERT INTO tbl_tenants (id, name, uuid, tenant_type_id, buildings, floors, rooms, area, lease_start_datetime_utc, lease_end_datetime_utc, is_input_counted, is_key_tenant, cost_center_id)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            ON DUPLICATE KEY UPDATE name=VALUES(name)
        """, (tid, name, uuid, tenant_type_id, buildings, floors, rooms, area, start_date, end_date, is_counted, is_key, cost_id))
    print(f"  ✓ 添加 {len(tenants)} 个租户")
    
    # 租户与仪表关联
    tenant_meters = [
        (1, 1, 1), (2, 1, 4), (3, 2, 3)
    ]
    for tmid, tenant_id, meter_id in tenant_meters:
        cursor.execute("""
            INSERT INTO tbl_tenants_meters (id, tenant_id, meter_id)
            VALUES (%s, %s, %s)
            ON DUPLICATE KEY UPDATE tenant_id=VALUES(tenant_id)
        """, (tmid, tenant_id, meter_id))
    
    # 4. 添加商店类型和商店
    print("\n[4/8] 添加商店...")
    cursor.execute("""
        INSERT INTO tbl_store_types (id, name, uuid, description, simplified_code)
        VALUES (1, '便利店', 'store-type-1-uuid', '24小时便利店', 'CVS')
        ON DUPLICATE KEY UPDATE name=VALUES(name)
    """)
    
    stores = [
        (1, '1号便利店', 'store-1-uuid', '北京市朝阳区建国路1号', 39.9042, 116.4074, 100, 1, 1, 1, 1),
        (2, '2号便利店', 'store-2-uuid', '北京市海淀区中关村大街1号', 39.9788, 116.3106, 80, 1, 1, 1, 1),
    ]
    for sid, name, uuid, addr, lat, lng, area, store_type, is_counted, cost_id, contact_id in stores:
        cursor.execute("""
            INSERT INTO tbl_stores (id, name, uuid, address, latitude, longitude, area, store_type_id, is_input_counted, cost_center_id, contact_id)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            ON DUPLICATE KEY UPDATE name=VALUES(name)
        """, (sid, name, uuid, addr, lat, lng, area, store_type, is_counted, cost_id, contact_id))
    print(f"  ✓ 添加 {len(stores)} 个商店")
    
    # 商店与仪表关联
    store_meters = [
        (1, 1, 1), (2, 2, 2)
    ]
    for smid, store_id, meter_id in store_meters:
        cursor.execute("""
            INSERT INTO tbl_stores_meters (id, store_id, meter_id)
            VALUES (%s, %s, %s)
            ON DUPLICATE KEY UPDATE store_id=VALUES(store_id)
        """, (smid, store_id, meter_id))
    
    # 5. 添加虚拟表
    print("\n[5/8] 添加虚拟表...")
    virtual_meters = [
        (1, '总用电量', 'vm-total-elec-uuid', 1, 1, 1, 'SUM', '一楼+二楼+三楼用电合计'),
        (2, '总用水量', 'vm-total-water-uuid', 2, 1, 1, 'SUM', '一楼+二楼用水合计'),
    ]
    for vid, name, uuid, energy_cat_id, is_counted, cost_id, expression, desc in virtual_meters:
        cursor.execute("""
            INSERT INTO tbl_virtual_meters (id, name, uuid, energy_category_id, is_counted, cost_center_id, energy_item_id, description)
            VALUES (%s, %s, %s, %s, %s, %s, NULL, %s)
            ON DUPLICATE KEY UPDATE name=VALUES(name)
        """, (vid, name, uuid, energy_cat_id, is_counted, cost_id, desc))
    print(f"  ✓ 添加 {len(virtual_meters)} 个虚拟表")
    
    # 虚拟表与仪表关联
    vm_meters = [
        (1, 1, 1), (2, 1, 2), (3, 1, 3),  # 总用电量
        (4, 2, 4), (5, 2, 5),              # 总用水量
    ]
    for vmid, vm_id, meter_id in vm_meters:
        cursor.execute("""
            INSERT INTO tbl_virtual_meters_meters (id, virtual_meter_id, meter_id)
            VALUES (%s, %s, %s)
            ON DUPLICATE KEY UPDATE virtual_meter_id=VALUES(virtual_meter_id)
        """, (vmid, vm_id, meter_id))
    
    conn.commit()
    
    # 6. 生成设备能耗数据
    print("\n[6/8] 生成设备能耗数据...")
    cursor.execute("USE myems_energy_db")
    
    end_date = datetime.now().replace(minute=0, second=0, microsecond=0)
    start_date = end_date - timedelta(days=30)
    
    cursor.execute("DELETE FROM tbl_equipment_input_category_hourly WHERE start_datetime_utc >= %s", (start_date,))
    
    equipment_config = {
        1: {'meter_id': 1, 'ratio': 0.4},  # 中央空调1占一楼电表40%
        2: {'meter_id': 2, 'ratio': 0.5},  # 中央空调2占二楼电表50%
        3: {'meter_id': 3, 'ratio': 0.6},  # 注塑机占三楼电表60%
        4: {'meter_id': 1, 'ratio': 0.3},  # 照明占一楼电表30%
        5: {'meter_id': 1, 'ratio': 0.2},  # 电梯占一楼电表20%
    }
    
    data_count = 0
    for eq_id, config_data in equipment_config.items():
        meter_id = config_data['meter_id']
        ratio = config_data['ratio']
        
        cursor.execute(f"""
            INSERT INTO tbl_equipment_input_category_hourly 
            (equipment_id, energy_category_id, start_datetime_utc, actual_value)
            SELECT {eq_id}, 1, start_datetime_utc, actual_value * {ratio}
            FROM tbl_meter_hourly 
            WHERE meter_id = {meter_id}
            ON DUPLICATE KEY UPDATE actual_value = VALUES(actual_value)
        """)
        data_count += cursor.rowcount
    
    conn.commit()
    print(f"  ✓ 生成设备能耗数据: {data_count} 条")
    
    # 7. 生成租户能耗数据
    print("\n[7/8] 生成租户能耗数据...")
    
    # 租户A - 一楼电表和水表
    cursor.execute("""
        INSERT INTO tbl_tenant_input_category_hourly 
        (tenant_id, energy_category_id, start_datetime_utc, actual_value)
        SELECT 1, 1, start_datetime_utc, actual_value
        FROM tbl_meter_hourly 
        WHERE meter_id = 1
        ON DUPLICATE KEY UPDATE actual_value = VALUES(actual_value)
    """)
    
    cursor.execute("""
        INSERT INTO tbl_tenant_input_category_hourly 
        (tenant_id, energy_category_id, start_datetime_utc, actual_value)
        SELECT 1, 2, start_datetime_utc, actual_value
        FROM tbl_meter_hourly 
        WHERE meter_id = 4
        ON DUPLICATE KEY UPDATE actual_value = VALUES(actual_value)
    """)
    
    # 租户B - 三楼电表
    cursor.execute("""
        INSERT INTO tbl_tenant_input_category_hourly 
        (tenant_id, energy_category_id, start_datetime_utc, actual_value)
        SELECT 2, 1, start_datetime_utc, actual_value
        FROM tbl_meter_hourly 
        WHERE meter_id = 3
        ON DUPLICATE KEY UPDATE actual_value = VALUES(actual_value)
    """)
    
    conn.commit()
    print("  ✓ 租户能耗数据已生成")
    
    # 8. 生成商店能耗数据
    print("\n[8/8] 生成商店能耗数据...")
    
    cursor.execute("""
        INSERT INTO tbl_store_input_category_hourly 
        (store_id, energy_category_id, start_datetime_utc, actual_value)
        SELECT 1, 1, start_datetime_utc, actual_value
        FROM tbl_meter_hourly 
        WHERE meter_id = 1
        ON DUPLICATE KEY UPDATE actual_value = VALUES(actual_value)
    """)
    
    cursor.execute("""
        INSERT INTO tbl_store_input_category_hourly 
        (store_id, energy_category_id, start_datetime_utc, actual_value)
        SELECT 2, 1, start_datetime_utc, actual_value
        FROM tbl_meter_hourly 
        WHERE meter_id = 2
        ON DUPLICATE KEY UPDATE actual_value = VALUES(actual_value)
    """)
    
    conn.commit()
    print("  ✓ 商店能耗数据已生成")
    
    cursor.close()
    conn.close()
    
    print("\n" + "=" * 60)
    print("✅ 补充数据生成完成!")
    print("=" * 60)
    print("\n📊 新增数据统计:")
    print("  • 5 个房间")
    print("  • 5 个设备 (空调、生产线、照明、电梯)")
    print("  • 2 个租户")
    print("  • 2 个商店")
    print("  • 2 个虚拟表")
    print("  • 设备/租户/商店的历史能耗数据")
    print("\n🎯 刷新Web UI页面查看新增内容!")
    print("   - Equipment: 设备能耗分析")
    print("   - Tenant: 租户能耗分析")
    print("   - Store: 商店能耗分析")

if __name__ == '__main__':
    generate_additional_data()
