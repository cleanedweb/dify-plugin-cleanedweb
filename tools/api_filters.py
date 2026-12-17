from collections.abc import Generator
from typing import Any

from cleanedweb.exceptions import CleanedWebError
from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools.common import (
    InputError,
    client_for,
    describe_filters,
    error_text,
    json_object,
    text,
)


class ApiFiltersTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        try:
            api_id = text(tool_parameters.get("api_id"))
            endpoint_id = text(tool_parameters.get("endpoint_id"))
            if not api_id or not endpoint_id:
                raise InputError("Give the api_id and endpoint_id that find_api returned.")
            category = text(tool_parameters.get("category"))
            search = text(tool_parameters.get("search"))
            chosen = json_object(tool_parameters.get("filters"), "filters")
            with client_for(self.runtime.credentials) as cw:
                result = cw.catalog.filters(
                    api_id,
                    endpoint_id,
                    category=category or None,
                    search=search or None,
                    filters=chosen or None,
                )
        except InputError as exc:
            yield self.create_text_message(f"Invalid input: {exc} Nothing was charged.")
            return
        except CleanedWebError as exc:
            yield self.create_text_message(error_text(exc))
            return
        yield self.create_json_message(describe_filters(result))
