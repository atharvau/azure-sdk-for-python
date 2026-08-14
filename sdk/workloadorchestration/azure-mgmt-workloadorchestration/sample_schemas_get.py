# ------------------------------------------------------------------------------
# Local test sample: perform a GET on a Schema resource.
#
# Prerequisites:
#   pip install azure-identity
#   pip install -e .            (editable) OR install the built wheel (see below)
#
# Auth: uses DefaultAzureCredential. Easiest local option is `az login`.
#
# Configure via environment variables (or edit the fallbacks below):
#   AZURE_SUBSCRIPTION_ID   - target subscription id
#   WO_RESOURCE_GROUP       - resource group containing the schema
#   WO_SCHEMA_NAME          - the schema resource name
#
# Run:
#   python sample_schemas_get.py
# ------------------------------------------------------------------------------

import os
import json

from azure.identity import DefaultAzureCredential
from azure.core.exceptions import HttpResponseError, ResourceNotFoundError
from azure.mgmt.workloadorchestration import EdgeClient


def main() -> None:
    subscription_id = os.environ.get("AZURE_SUBSCRIPTION_ID", "<subscription-id>")
    resource_group = os.environ.get("WO_RESOURCE_GROUP", "<resource-group>")
    schema_name = os.environ.get("WO_SCHEMA_NAME", "<schema-name>")

    credential = DefaultAzureCredential()

    # api_version defaults to 2026-05-01-preview (the version this SDK was generated for).
    client = EdgeClient(
        credential=credential,
        subscription_id=subscription_id,
    )
    print(f"Configured API version: {client._config.api_version}")

    try:
        schema = client.schemas.get(
            resource_group_name=resource_group,
            schema_name=schema_name,
        )
        print("Schema retrieved successfully:")
        # Generated models are MutableMapping, so dict() works for pretty printing.
        print(json.dumps(dict(schema), indent=2, default=str))
    except ResourceNotFoundError as ex:
        print(f"Schema not found (404): {ex.message}")
    except HttpResponseError as ex:
        print(f"Service returned an error ({ex.status_code}): {ex.message}")


if __name__ == "__main__":
    main()
