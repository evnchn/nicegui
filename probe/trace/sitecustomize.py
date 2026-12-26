"""Log when each line of the examples and of NiceGUI runs for the first time."""
import os
import sys
import time

if os.environ.get('TRACE_NAME') and hasattr(sys, 'monitoring'):
    ROOT = os.environ['TRACE_ROOT'] + '/'
    LOG = os.open(f'{os.environ["TRACE_DIR"]}/{os.environ["TRACE_NAME"]}.lines', os.O_CREAT | os.O_APPEND | os.O_WRONLY)
    MON = sys.monitoring

    def on_line(code, line):
        name = code.co_filename
        if name.startswith(ROOT) and '/.venv/' not in name and '/probe/' not in name:
            os.write(LOG, f'{time.time():.3f} {name[len(ROOT):]}:{line} {code.co_name}\n'.encode())
        return MON.DISABLE

    MON.use_tool_id(5, 'first-hit')
    MON.register_callback(5, MON.events.LINE, on_line)
    MON.set_events(5, MON.events.LINE)
