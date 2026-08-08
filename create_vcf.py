import csv

def create_vcf(csv_file, output_file):
    with open(csv_file, newline='', encoding='utf-8') as source:
        rows = csv.DictReader(source)
        with open(output_file, 'w', encoding='utf-8') as target:
            for row in rows:
                name = row['business_code'] + row['name'].strip().replace(' ', '_').upper()
                phone = row['phone'].replace(' ', '').replace('-', '')
                target.write('BEGIN:VCARD\nVERSION:3.0\n')
                target.write(f'FN:{name}\nN:{name};;;;\n')
                target.write(f'TEL;TYPE=CELL:{phone}\nEND:VCARD\n')

create_vcf('sample_contacts.csv', 'sample_contacts.vcf')
print('VCF created successfully.')
