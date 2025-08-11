import sys
from cyclonedx.factory import SbomFactory
from cyclonedx.model import Component, ComponentType
from cyclonedx.output.json import JsonV1Dot4

output_file = sys.argv[1] if len(sys.argv) > 1 else "sbom.json"
factory = SbomFactory()
bom = factory.create_bom()
main_component = Component(
    name="mcp-devsecops-pipeline",
    version="1.0.0",
    component_type=ComponentType.APPLICATION,
)
bom.add_component(main_component)
output = JsonV1Dot4(bom)
with open(output_file, "w") as f:
    f.write(output.output_as_string())
print(f"SBOM generated: {output_file}")
