import csv

def csv_to_markdown(csv_file):
    with open(csv_file, 'r') as f:
        reader = csv.reader(f)
        rows = list(reader)

    # Generate Markdown table
    markdown = '| ' + ' | '.join(rows[0]) + ' |\n'  # Header row
    markdown += '| ' + ' | '.join(['-' * len(col) for col in rows[0]]) + ' |\n'  # Divider
    for row in rows[1:]:
        markdown += '| ' + ' | '.join(row) + ' |\n'

    return markdown

# Input CSV filename
csv_file = 'outputs/summary.csv'

# Convert and print Markdown table
markdown_table = csv_to_markdown(csv_file)
print(markdown_table)

