from eligibility_engine import EligibilityEngine

ee = EligibilityEngine()
profile = {
    'income_range': '0-50000',
    'state': 'Punjab',
    'occupation': 'farmer',
    'age_group': '35-60',
    'gender': 'male'
}

schemes = ee.match_schemes(profile)
print(f'Found {len(schemes)} schemes\n')
print('Top 3 schemes:')
for i, s in enumerate(schemes[:3]):
    print(f'{i+1}. {s["name"]} - Score: {s["match_score"]}')
    print(f'   Reasons: {", ".join(s["eligibility_reasons"])}')
    print()
