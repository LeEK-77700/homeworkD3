import argparse
from course_organizer import generate_plan, execute_plan

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--source', required=True)
    p.add_argument('--target', required=True)
    p.add_argument('--dry-run', action='store_true')
    p.add_argument('--mode', choices=['copy', 'move'], default='copy')
    args = p.parse_args()

    print(f"源：{args.source} 目标：{args.target}")
    print("预览模式\n" if args.dry_run else "执行模式\n")

    plan = generate_plan(args.source, args.target)
    if not plan:
        return

    if args.dry_run:
        print("\n整理计划：")
        for item in plan:
            print(f" {item['src']} -> {item['dest']}")
        print(f"\n总计：{len(plan)}个文件")
        return

    stats, details = execute_plan(plan, args.mode)

    for d in details:
        print(f"  {d}")
    for cat, cnt in stats.items():
        print(f"  {cat}: {cnt}个")

if __name__ == '__main__':
    main()