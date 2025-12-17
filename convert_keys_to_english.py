#!/usr/bin/env python3
"""
Convert Japanese keys in JSONL files to English keys.
"""
import json
import sys
from pathlib import Path

# Key mapping from Japanese to English
KEY_MAPPING = {
    "ななこ_exampleプロンプト": "nanako_example_prompt",
    "ななこ_prompt(問題文)": "nanako_prompt_problem_statement",
    "ななこ_prompt(問題文のみ)": "nanako_prompt_problem_statement_only",
    "ななこ_readmeとexampleプロンプト": "nanako_readme_and_example_prompt",
    "ななこ_readmeプロンプト": "nanako_readme_prompt",
    "ななこ_エージェントモードプロンプト": "nanako_agent_mode_prompt",
    "ななこ_仕様書なしプロンプト": "nanako_prompt_without_specification",
    "ななこtest": "nanako_test",
    "ななこコード（仕様書なし）": "nanako_code_without_specification",
    "ななこ出力コード": "nanako_output_code",
    "チャット名": "chat_name",
    "不正解０実行可能１正解２": "result_0_incorrect_1_executable_2_correct",
    "備考": "nanako_remarks",
    "全部ななこか": "all_nanako_flag",
    "思考時間": "thinking_time",
    "思考時間[min]": "thinking_time_minutes",
    "採点": "nanako_results",
    "推論過程": "inference_process",
    "正解": "correct_answer",
    "正解コード": "correct_code",
    "難易度": "difficulty",
}


def convert_keys(obj):
    """Convert Japanese keys to English keys in a dictionary."""
    if not isinstance(obj, dict):
        return obj

    new_obj = {}
    for key, value in obj.items():
        new_key = KEY_MAPPING.get(key, key)
        new_obj[new_key] = value
    return new_obj


def convert_jsonl_file(input_path):
    """Convert keys in a JSONL file."""
    input_path = Path(input_path)
    output_path = input_path.with_suffix('.jsonl')

    print(f"Converting {input_path}...")

    lines_converted = 0
    keys_converted = {}

    # Read and convert
    output_lines = []
    with open(input_path, 'r', encoding='utf-8') as f:
        for line_num, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue

            try:
                obj = json.loads(line)
                # Track which keys were converted
                for key in obj.keys():
                    if key in KEY_MAPPING:
                        keys_converted[key] = keys_converted.get(key, 0) + 1

                new_obj = convert_keys(obj)
                output_lines.append(json.dumps(new_obj, ensure_ascii=False))
                lines_converted += 1
            except json.JSONDecodeError as e:
                print(f"  Warning: Failed to parse line {line_num}: {e}", file=sys.stderr)

    # Write converted content
    with open(output_path, 'w', encoding='utf-8') as f:
        for line in output_lines:
            f.write(line + '\n')

    print(f"  ✓ Converted {lines_converted} lines")
    if keys_converted:
        print(f"  ✓ Keys converted:")
        for key, count in sorted(keys_converted.items()):
            print(f"    - {key} → {KEY_MAPPING[key]} ({count}x)")
    print()


def main():
    """Main function."""
    base_dir = Path(__file__).parent / "GPT5.1"

    files = [
        "add_exsample_projectmode.jsonl",
        "add_readme_exsample_projectmode.jsonl",
        "add_readme_projectmode.jsonl",
        "agentmode.jsonl",
        "no_specification_projectmode.jsonl",
        "problem_only.jsonl",
    ]

    print("=" * 60)
    print("Converting JSONL files to English keys")
    print("=" * 60)
    print()

    for filename in files:
        file_path = base_dir / filename
        if file_path.exists():
            convert_jsonl_file(file_path)
        else:
            print(f"Warning: {file_path} not found, skipping...")

    print("=" * 60)
    print("Conversion complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()
