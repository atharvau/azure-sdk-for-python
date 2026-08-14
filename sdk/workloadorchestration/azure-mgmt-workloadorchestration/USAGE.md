# azure-mgmt-workloadorchestration — Local Usage Guide

Management-plane Python SDK for **Microsoft.Edge** Workload Orchestration, generated from TypeSpec.

- **Package:** `azure-mgmt-workloadorchestration`
- **Version:** `1.0.0b1`
- **Client class:** `EdgeClient`
- **API version (default):** `2026-05-01-preview`
- **Spec source:** `specification/edge/resource-manager/Microsoft.Edge/configurationmanager` (azure-rest-api-specs)

> This is a preview build pinned to `2026-05-01-preview`. The TypeSpec also defines `2026-03-01`
> and `2026-06-01`; pass `api_version="..."` to the client to target a different version if the
> package is regenerated for it.

---

## 1. Install

Pick one of the following.

### Option A — Editable install (recommended for development)
Picks up code changes without reinstalling.
```powershell
cd sdk\workloadorchestration\azure-mgmt-workloadorchestration
pip install -e .
pip install azure-identity
```

### Option B — Install the prebuilt wheel
```powershell
pip install dist\azure_mgmt_workloadorchestration-1.0.0b1-py3-none-any.whl azure-identity
```

### (Re)building the wheel yourself
```powershell
cd sdk\workloadorchestration\azure-mgmt-workloadorchestration
pip install build
python -m build          # produces dist\*.whl and dist\*.tar.gz
```

---

## 2. Authenticate

The SDK uses `azure-identity`. The simplest local option is Azure CLI login:
```powershell
az login
az account set --subscription <your-subscription-id>
```
`DefaultAzureCredential` will automatically use your `az` session.

---

## 3. Quickstart — GET a Schema

```python
import os
from azure.identity import DefaultAzureCredential
from azure.mgmt.workloadorchestration import EdgeClient

client = EdgeClient(
    credential=DefaultAzureCredential(),
    subscription_id=os.environ["AZURE_SUBSCRIPTION_ID"],
)

schema = client.schemas.get(
    resource_group_name="my-rg",
    schema_name="my-schema",
)
print(schema.id, schema.name)
print(dict(schema))   # models are MutableMapping
```

A ready-to-run version is included: **`sample_schemas_get.py`** (reads
`AZURE_SUBSCRIPTION_ID`, `WO_RESOURCE_GROUP`, `WO_SCHEMA_NAME` from the environment).

```powershell
$env:AZURE_SUBSCRIPTION_ID="<sub>"
$env:WO_RESOURCE_GROUP="<rg>"
$env:WO_SCHEMA_NAME="<schema>"
python sample_schemas_get.py
```

Expected output (verified against a live resource):
```
Configured API version: 2026-05-01-preview
Schema retrieved successfully:
{
  "id": ".../providers/Microsoft.Edge/schemas/<name>",
  "name": "<name>",
  "type": "microsoft.edge/schemas",
  "location": "centraluseuap",
  "properties": {"provisioningState": "Succeeded"}
}
```

---

## 4. Operation groups

The client exposes 29 operation groups (mgmt-plane), including:

`schemas`, `schema_versions`, `dynamic_schemas`, `dynamic_schema_versions`, `schema_references`,
`solutions`, `solution_versions`, `solution_templates`, `solution_template_versions`,
`solution_deployments`, `solution_metadatas`, `solution_schemas`, `targets`, `instances`,
`instance_histories`, `config_templates`, `config_template_versions`, `config_template_schemas`,
`config_template_metadatas`, `contexts`, `site_references`, `workflows`, `workflow_versions`,
`executions`, `diagnostics`, `jobs`, `hierarchy_configuration_metadatas`, `solution_metadata_versions`,
`hierarchy_configuration_metadata_versions`.

Each supports the standard `get` / `create_or_update` / `update` / `delete` / `list_by_*` methods
where defined by the service.

### Async
An async client is available under `azure.mgmt.workloadorchestration.aio.EdgeClient`
(use `await` and `async for`).

---

## 5. More samples

See the `generated_samples/` folder for auto-generated examples covering every operation, and
`generated_tests/` for the generated test scaffolding.
