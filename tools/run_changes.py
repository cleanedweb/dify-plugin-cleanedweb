from collections.abc import Generator
from typing import Any

from cleanedweb.exceptions import CleanedWebError
from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools.common import (
    InputError,
    client_for,
    describe_changes,
    error_text,
    split_list,
    text,
    watched_events,
)


class RunChangesTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        try:
            run_id = text(tool_parameters.get("run_id"))
            if not run_id:
                raise InputError("Give the run_id that run_api returned.")
            against = text(tool_parameters.get("against")) or None
            fields = split_list(tool_parameters.get("fields")) or None
            on = watched_events(tool_parameters.get("on")) or None
            with client_for(self.runtime.credentials) as cw:
                changes = cw.runs.changes(run_id, against=against, fields=fields, on=on)
        except InputError as exc:
            yield self.create_text_message(f"Invalid input: {exc} Nothing was charged.")
            return
        except CleanedWebError as exc:
            yield self.create_text_message(error_text(exc))
            return
        yield self.create_json_message(describe_changes(changes))
