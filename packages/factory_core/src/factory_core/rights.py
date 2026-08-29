from inkborne_schemas import LineageEvidence, SummaryStatus
from .errors import RightsGateError
from .registry import ModelRegistry

def validate_dependencies(dependencies, registry: ModelRegistry) -> None:
    for dependency in dependencies:
        rule = registry.resolve(dependency)
        if rule.summary_status in {SummaryStatus.RED, SummaryStatus.DENY_PRODUCTION}:
            raise RightsGateError(f"dependency denied: {dependency.component_id}")
        rights = rule.rights
        if rights.code_commercial_use is not True:
            raise RightsGateError(f"commercial code use not approved: {dependency.component_id}")
        if rights.weights_commercial_use is not True:
            raise RightsGateError(f"commercial weights use not approved: {dependency.component_id}")
        if rights.output_commercial_use is not True:
            raise RightsGateError(f"commercial output use not approved: {dependency.component_id}")
        if rights.lineage_evidence != LineageEvidence.REVIEWED:
            raise RightsGateError(f"lineage incomplete: {dependency.component_id}")
        if not dependency.factory_only and rights.ship_rights is not True:
            raise RightsGateError(f"component may not ship: {dependency.component_id}")
