import json
import os
import sys


class HKLandscapeArchitectDispatcher:
    def __init__(self):
        self.base_path = os.path.dirname(os.path.abspath(__file__))
        self.sub_skills_base = os.path.join(self.base_path, "hk-landscape-architect/sub_skills")

        self.valid_skills = [
            "hk-la-pnap-bd-greenery-openspace",
            "hk-la-tree-tpo-lao",
            "hk-la-slope-geotech-coordination",
            "hk-la-hardscape-drainage-lighting",
            "hk-la-subtropical-planting-uhi-typhoon",
            "hk-la-blue-green-stormwater-wsud",
            "hk-la-biodiversity-confined-sites",
            "hk-la-stakeholder-coordination-govt",
            "hk-la-beam-plus-landscape",
            "hk-la-bim-landscape-integration",
            "hk-la-visual-impact-assessment",
            "hk-la-podium-rooftop-on-structure",
            "hk-la-barrier-free-open-space",
            "hk-la-nursery-procurement-inspection",
            "hk-la-establishment-maintenance-manuals",
            "hk-la-bq-tender-market-benchmarking",
            "hk-la-public-consultation-district",
            "hk-la-microclimate-outdoor-comfort",
        ]

    def load_sub_skill(self, skill_id):
        """Load sub_skills/{id}/{id}.md and optional references listing."""
        if skill_id not in self.valid_skills:
            return {"error": f"Skill ID '{skill_id}' not recognized."}

        file_path = os.path.join(self.sub_skills_base, skill_id, f"{skill_id}.md")
        ref_path = os.path.join(self.sub_skills_base, skill_id, "references")

        try:
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()

            available_refs = []
            if os.path.exists(ref_path):
                available_refs = os.listdir(ref_path)

            return {
                "status": "success",
                "skill_id": skill_id,
                "instructions": content,
                "references_available": available_refs,
            }
        except FileNotFoundError:
            return {"error": f"Expected file at {file_path} not found."}
        except OSError as e:
            return {"error": str(e)}


def main():
    try:
        raw_input = sys.stdin.read()
        if not raw_input:
            return

        input_data = json.loads(raw_input)
        tool_name = input_data.get("tool")
        arguments = input_data.get("arguments", {})

        dispatcher = HKLandscapeArchitectDispatcher()

        if tool_name == "load_sub_skill":
            result = dispatcher.load_sub_skill(arguments.get("skill_id"))
        else:
            result = {"error": f"Unknown tool: {tool_name}"}

        sys.stdout.write(json.dumps(result))

    except Exception as e:
        sys.stdout.write(json.dumps({"error": f"Dispatcher Error: {str(e)}"}))


if __name__ == "__main__":
    main()
