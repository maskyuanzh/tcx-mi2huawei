import sys
import xml.etree.ElementTree as ET
from pathlib import Path

def fix_mi_tcx(input_path, output_path, sport_type="Running"):
    """
    核心清洗逻辑：修复小米 TCX 格式适配华为
    """
    try:
        namespace = "http://www.garmin.com/xmlschemas/TrainingCenterDatabase/v2"
        ET.register_namespace('', namespace)
        ns = {'tcx': namespace}

        tree = ET.parse(input_path)
        root = tree.getroot()

        # 1. 抹除小米痕迹
        if 'creator' in root.attrib:
            del root.attrib['creator']

        # 2. 修复 Activity
        for activity in root.findall('.//tcx:Activity', ns):
            if activity.get('Sport') == "":
                activity.set('Sport', sport_type)

            id_tag = activity.find('tcx:Id', ns)
            start_time = id_tag.text if id_tag is not None else ""

            # 3. 修复 Lap
            for lap in activity.findall('tcx:Lap', ns):
                if 'StartTime' not in lap.attrib and start_time:
                    lap.set('StartTime', start_time)

                steps = lap.find('tcx:Steps', ns)
                if steps is not None:
                    lap.remove(steps)

                if lap.find('tcx:Intensity', ns) is None:
                    intensity = ET.Element(f"{{{namespace}}}Intensity")
                    intensity.text = "Active"
                    lap.append(intensity)

                if lap.find('tcx:TriggerMethod', ns) is None:
                    trigger = ET.Element(f"{{{namespace}}}TriggerMethod")
                    trigger.text = "Manual"
                    lap.append(trigger)

        # 写入文件
        tree.write(output_path, encoding='UTF-8', xml_declaration=True)
        print(f"✅ 成功: {input_path.name} -> {output_path.name}")
        
    except Exception as e:
        print(f"❌ 失败: {input_path.name}, 错误原因: {e}")

def main():
    # 检查终端是否输入了参数
    if len(sys.argv) < 2:
        print("💡 用法提示:")
        print("  处理单文件: python program.py a.tcx")
        print("  处理文件夹: python program.py a")
        sys.exit(1)

    # 获取终端输入的路径并转换为 Path 对象
    input_str = sys.argv[1]
    input_path = Path(input_str)

    if not input_path.exists():
        print(f"❌ 找不到指定的路径: {input_path}")
        sys.exit(1)

    # ==========================================
    # 场景 1：输入的是单个文件 (例如 a.tcx)
    # ==========================================
    if input_path.is_file():
        if input_path.suffix.lower() == '.tcx':
            # 生成 a-hw.tcx
            output_path = input_path.with_name(f"{input_path.stem}-hw.tcx")
            print(f"🏃 正在处理单文件: {input_path.name}")
            fix_mi_tcx(input_path, output_path)
        else:
            print(f"❌ 请输入以 .tcx 结尾的运动文件。")

    # ==========================================
    # 场景 2：输入的是文件夹 (例如 a)
    # ==========================================
    elif input_path.is_dir():
        # 生成 a-hw 文件夹路径
        output_dir = input_path.with_name(f"{input_path.name}-hw")
        # 自动创建输出文件夹（如果存在则不报错）
        output_dir.mkdir(parents=True, exist_ok=True)
        
        # 找出文件夹里所有的 tcx 文件（忽略大小写后缀）
        tcx_files = [f for f in input_path.iterdir() if f.is_file() and f.suffix.lower() == '.tcx']
        
        if not tcx_files:
            print(f"⚠️ 文件夹 '{input_path.name}' 中没有找到任何 TCX 文件。")
            sys.exit(0)
            
        print(f"📁 找到 {len(tcx_files)} 个 TCX 文件，准备批量转换到 '{output_dir.name}' 目录...")
        
        # 批量处理
        for f in tcx_files:
            out_f = output_dir / f.name
            fix_mi_tcx(f, out_f)
            
        print(f"🎉 批量转换完毕！请检查 {output_dir.name} 文件夹。")

if __name__ == '__main__':
    main()