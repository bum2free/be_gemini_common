from enum import Enum
from typing import Optional, List, Dict, Any, Generator, Tuple
import json

class GeminiEventType(Enum):
    THINKING = "thinking"      # Assistant intent/thought process
    TOOL_USE = "tool_use"      # A tool is being invoked
    TOOL_RESULT = "tool_result" # Result of a tool execution
    ANSWER = "answer"          # The final consolidated response
    ERROR = "error"            # Execution or parsing error

class GeminiParser:
    """
    Stateful parser for Gemini CLI streaming JSON output.
    Centralizes the logic for identifying thinking logs vs final answers.
    """
    def __init__(self):
        self.thinking_log: List[str] = []
        self.assistant_content: List[str] = []
        self._pending_chunks: List[str] = []
        self.full_raw_log: List[str] = []

    def feed(self, line: str) -> Generator[Dict[str, Any], None, None]:
        """
        Processes a single line of output and yields high-level events.
        """
        if not line:
            return

        self.full_raw_log.append(line)
        
        stripped_line = line.strip()
        if not stripped_line:
            return

        try:
            event = json.loads(stripped_line)
            event_type = event.get("type")

            if event_type == "message" and event.get("role") == "assistant":
                content = event.get("content", "")
                self._pending_chunks.append(content)

            elif event_type == "tool_use":
                # Chunks before a tool use are identified as "thinking" or "intent"
                if self._pending_chunks:
                    text = "".join(self._pending_chunks)
                    self.thinking_log.append(text)
                    self._pending_chunks = []
                    yield {"type": GeminiEventType.THINKING, "content": text}
                
                yield {"type": GeminiEventType.TOOL_USE, "content": event.get("tool")}

            elif event_type == "tool_result":
                yield {"type": GeminiEventType.TOOL_RESULT, "content": event.get("result")}

            elif event_type == "result":
                # Chunks before 'result' event are the consolidated 'final answer'
                if self._pending_chunks:
                    text = "".join(self._pending_chunks)
                    self.assistant_content.append(text)
                    self._pending_chunks = []
                    yield {"type": GeminiEventType.ANSWER, "content": text}

        except json.JSONDecodeError:
            # Skip lines that aren't valid JSON (e.g. system logs or manual echo)
            pass

    def finalize(self) -> Tuple[str, str]:
        """
        Processes any remaining chunks if the stream closed without a 'result' event.
        Returns: (final_answer, full_thinking_log)
        """
        if self._pending_chunks:
            text = "".join(self._pending_chunks)
            self.assistant_content.append(text)
            self._pending_chunks = []
        
        final_answer = "".join(self.assistant_content).strip()
        thinking_text = "".join(self.thinking_log)
        return final_answer, thinking_text
