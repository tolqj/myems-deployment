"""
MyEMS 演示数据生成脚本
生成仪表、数据点和历史能耗数据
"""
import mysql.connector
from datetime import datetime, timedelta
import random

# 数据库连接
config = {
    'host': '127.0.0.1',
    'user': 'root',
    'password': 'root',
    'charset': 'utf8mb4'
}

def generate_demo_data():
    conn = mysql.connector.connect(**config)
    cursor = conn.cursor()
    
    print("=" * 50)
    print("MyEMS 演示数据生成")
    print("=" * 50)
    
    # 1. 创建网关
    print("\n[1/6] 创建网关...")
    cursor.execute("USE myems_system_db")
    cursor.execute("""
        INSERT INTO tbl_gateways (id, name, uuid, token, last_seen_datetime_utc) 
        VALUES (1, 'Demo Gateway', 'gw-uuid-1111-2222-333344445555', 'demo-token-12345', NOW())
        ON DUPLICATE KEY UPDATE name=VALUES(name)
    """)
    print("  ✓ 网关已创建")
    
    # 2. 创建数据源
    print("\n[2/6] 创建数据源...")
    cursor.execute("""
        INSERT INTO tbl_data_sources (id, name, uuid, gateway_id, protocol, connection) 
        VALUES (1, 'Demo Source', 'ds-uuid-1111-2222-333344445555', 1, 'virtual', '{"host": "127.0.0.1"}')
        ON DUPLICATE KEY UPDATE name=VALUES(name)
    """)
    print("  ✓ 数据源已创建")
    
    # 3. 创建数据点
    print("\n[3/6] 创建数据点...")
    points = [
        (1, '电表-一楼', 'ENERGY_VALUE', 'kWh'),
        (2, '电表-二楼', 'ENERGY_VALUE', 'kWh'),
        (3, '电表-三楼', 'ENERGY_VALUE', 'kWh'),
        (4, '水表-一楼', 'ENERGY_VALUE', 'm3'),
        (5, '水表-二楼', 'ENERGY_VALUE', 'm3'),
    ]
    for pid, name, obj_type, units in points:
        cursor.execute("""
            INSERT INTO tbl_points (id, name, data_source_id, object_type, units, low_limit, high_limit, ratio, is_trend, is_virtual, address) 
            VALUES (%s, %s, 1, %s, %s, 0, 999999999, 1.0, 1, 0, '{}')
            ON DUPLICATE KEY UPDATE name=VALUES(name)
        """, (pid, name, obj_type, units))
    print(f"  ✓ {len(points)} 个数据点已创建")
    
    # 4. 创建仪表
    print("\n[4/6] 创建仪表...")
    meters = [
        (1, '一楼电表', 'm1-uuid-1111-2222-333344445555', 1, 0, 10000),  # 电
        (2, '二楼电表', 'm2-uuid-2222-3333-444455556666', 1, 0, 10000),
        (3, '三楼电表', 'm3-uuid-3333-4444-555566667777', 1, 0, 10000),
        (4, '一楼水表', 'm4-uuid-4444-5555-666677778888', 2, 0, 1000),  # 水
        (5, '二楼水表', 'm5-uuid-5555-6666-777788889999', 2, 0, 1000),
    ]
    for mid, name, uuid, energy_cat_id, low_limit, high_limit in meters:
        cursor.execute("""
            INSERT INTO tbl_meters (id, name, uuid, energy_category_id, is_counted, hourly_low_limit, hourly_high_limit, cost_center_id) 
            VALUES (%s, %s, %s, %s, 1, %s, %s, 1)
            ON DUPLICATE KEY UPDATE name=VALUES(name)
        """, (mid, name, uuid, energy_cat_id, low_limit, high_limit))
    print(f"  ✓ {len(meters)} 个仪表已创建")
    
    # 5. 仪表与数据点关联
    print("\n[5/6] 关联仪表和数据点...")
    for i in range(1, 6):
        cursor.execute("""
            INSERT INTO tbl_meters_points (id, meter_id, point_id) 
            VALUES (%s, %s, %s)
            ON DUPLICATE KEY UPDATE meter_id=VALUES(meter_id)
        """, (i, i, i))
    
    # 空间与仪表关联
    space_meters = [
        (1, 2, 1), (2, 3, 2), (3, 4, 3),  # 楼层与电表
        (4, 2, 4), (5, 3, 5),              # 楼层与水表
        (6, 1, 1), (7, 1, 2), (8, 1, 3), (9, 1, 4), (10, 1, 5),  # 根空间
    ]
    for smid, space_id, meter_id in space_meters:
        cursor.execute("""
            INSERT INTO tbl_spaces_meters (id, space_id, meter_id) 
            VALUES (%s, %s, %s)
            ON DUPLICATE KEY UPDATE space_id=VALUES(space_id)
        """, (smid, space_id, meter_id))
    print("  ✓ 关联完成")
    
    conn.commit()
    
    # 6. 生成历史能耗数据
    print("\n[6/6] 生成历史能耗数据...")
    
    # 生成过去30天的小时数据
    cursor.execute("USE myems_energy_db")
    
    end_date = datetime.now().replace(minute=0, second=0, microsecond=0)
    start_date = end_date - timedelta(days=30)
    
    # 清除旧数据
    cursor.execute("DELETE FROM tbl_meter_hourly WHERE start_datetime_utc >= %s", (start_date,))
    
    current = start_date
    data_count = 0
    
    # 每个仪表的基础用量和波动
    meter_config = {
        1: {'base': 50, 'var': 20, 'peak_factor': 1.5},   # 一楼电表
        2: {'base': 80, 'var': 30, 'peak_factor': 1.8},   # 二楼电表
        3: {'base': 60, 'var': 25, 'peak_factor': 1.6},   # 三楼电表
        4: {'base': 5, 'var': 3, 'peak_factor': 1.2},     # 一楼水表
        5: {'base': 8, 'var': 4, 'peak_factor': 1.3},     # 二楼水表
    }
    
    while current < end_date:
        hour = current.hour
        weekday = current.weekday()
        
        # 工作时间系数 (9-18点工作时间能耗高)
        if 9 <= hour <= 18 and weekday < 5:
            time_factor = 1.5
        elif 6 <= hour <= 22:
            time_factor = 1.0
        else:
            time_factor = 0.3
        
        for meter_id, cfg in meter_config.items():
            base = cfg['base']
            var = cfg['var']
            
            # 计算能耗值
            value = (base + random.uniform(-var, var)) * time_factor
            value = max(0, value)
            
            cursor.execute("""
                INSERT INTO tbl_meter_hourly 
                (meter_id, start_datetime_utc, actual_value) 
                VALUES (%s, %s, %s)
            """, (meter_id, current, round(value, 2)))
            data_count += 1
        
        current += timedelta(hours=1)
    
    conn.commit()
    print(f"  ✓ 生成 {data_count} 条小时能耗数据")
    
    # 生成日汇总数据
    print("\n生成日汇总数据...")
    cursor.execute("""
        INSERT INTO tbl_meter_daily (meter_id, start_datetime_utc, actual_value)
        SELECT meter_id, DATE(start_datetime_utc), SUM(actual_value)
        FROM tbl_meter_hourly
        GROUP BY meter_id, DATE(start_datetime_utc)
        ON DUPLICATE KEY UPDATE actual_value = VALUES(actual_value)
    """)
    conn.commit()
    print("  ✓ 日汇总数据已生成")
    
    # 生成空间能耗汇总
    print("\n生成空间能耗汇总...")
    cursor.execute("USE myems_energy_db")
    
    # 检查表是否存在
    cursor.execute("SHOW TABLES LIKE 'tbl_space_input_category_hourly'")
    if cursor.fetchone():
        # 清除并重新生成
        cursor.execute("DELETE FROM tbl_space_input_category_hourly WHERE start_datetime_utc >= %s", (start_date,))
        
        # 为每个空间生成能耗数据
        space_meter_mapping = {
            1: [1, 2, 3, 4, 5],  # 根空间 - 所有仪表
            2: [1, 4],           # 一楼
            3: [2, 5],           # 二楼
            4: [3],              # 三楼
        }
        
        for space_id, meter_ids in space_meter_mapping.items():
            # 电(energy_category_id=1)
            elec_meters = [m for m in meter_ids if m <= 3]
            if elec_meters:
                cursor.execute(f"""
                    INSERT INTO tbl_space_input_category_hourly 
                    (space_id, energy_category_id, start_datetime_utc, actual_value)
                    SELECT {space_id}, 1, start_datetime_utc, SUM(actual_value)
                    FROM tbl_meter_hourly 
                    WHERE meter_id IN ({','.join(map(str, elec_meters))})
                    GROUP BY start_datetime_utc
                    ON DUPLICATE KEY UPDATE actual_value = VALUES(actual_value)
                """)
            
            # 水(energy_category_id=2)
            water_meters = [m for m in meter_ids if m > 3]
            if water_meters:
                cursor.execute(f"""
                    INSERT INTO tbl_space_input_category_hourly 
                    (space_id, energy_category_id, start_datetime_utc, actual_value)
                    SELECT {space_id}, 2, start_datetime_utc, SUM(actual_value)
                    FROM tbl_meter_hourly 
                    WHERE meter_id IN ({','.join(map(str, water_meters))})
                    GROUP BY start_datetime_utc
                    ON DUPLICATE KEY UPDATE actual_value = VALUES(actual_value)
                """)
        
        conn.commit()
        print("  ✓ 空间能耗汇总已生成")
    
    cursor.close()
    conn.close()
    
    print("\n" + "=" * 50)
    print("✅ 演示数据生成完成!")
    print("=" * 50)
    print("\n📊 已生成数据:")
    print("  • 1 个网关")
    print("  • 1 个数据源")
    print("  • 5 个数据点")
    print("  • 5 个仪表 (3电表 + 2水表)")
    print("  • 30天历史能耗数据")
    print("\n🎯 现在刷新 Web UI 页面查看数据!")

if __name__ == '__main__':
    generate_demo_data()
