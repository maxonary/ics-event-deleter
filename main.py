#!/usr/bin/env python3

import argparse
import os
import re


def change_ics_entries_to_delete(input_file, output_file):
    with open(input_file, 'r') as file:
        ics_content = file.read()

    updated_ics_content = re.sub(r'BEGIN:VEVENT.*?END:VEVENT', replace_with_delete, ics_content, flags=re.DOTALL)

    with open(output_file, 'w') as file:
        file.write(updated_ics_content)


def replace_with_delete(match):
    event = match.group(0)
    uid_match = re.search(r'UID:.*', event)
    if uid_match:
        cancel_event = re.sub(r'^STATUS:.*\n', '', event, flags=re.MULTILINE)
        cancel_event = re.sub(r'^METHOD:.*\n', '', cancel_event, flags=re.MULTILINE)
        cancel_event = cancel_event.replace('BEGIN:VEVENT', 'BEGIN:VEVENT\nMETHOD:CANCEL\nSTATUS:CANCELLED')
        return cancel_event
    return event


# Get file names from command line
parser = argparse.ArgumentParser(description="""
    iCalendar Event Deleter
    reads all events from the input .ics file,
    marks each event as canceled by adding METHOD:CANCEL and STATUS:CANCELLED properties.
    and writes the modified events to a new output .ics file.
    """)
parser.add_argument('input', nargs='?', default='calendar.ics', help="Input ICS File Name")
parser.add_argument('output', nargs='?', default='calendar_deleted.ics', help="Output ICS File Name")
args = parser.parse_args()

input_file = args.input
output_file = args.output

# If the output file has no specified path, save it in the same directory as the input file
if not os.path.dirname(output_file):
    output_file = os.path.join(os.path.dirname(os.path.abspath(input_file)),
                               output_file)

change_ics_entries_to_delete(input_file, output_file)
print(f"Updated calendar saved to {output_file}")
