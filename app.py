import re
from collections import Counter

STOP = set('a an the and or to of in for with is are be as on by at from you your we our will must have has that this'.split())

def keywords(text):
    return set(re.findall(r'[a-z][a-z0-9+#.-]*', text.lower())) - STOP

def analyze(resume, job):
    required = keywords(job)
    matched = required & keywords(resume)
    return {'score': round(100 * len(matched) / len(required)) if required else 0,
            'matched': sorted(matched), 'missing': sorted(required - matched)}

if __name__ == '__main__':
    import argparse
    from pathlib import Path
    parser = argparse.ArgumentParser(description='Compare resume and job description text files')
    parser.add_argument('resume')
    parser.add_argument('job')
    args = parser.parse_args()
    result = analyze(Path(args.resume).read_text(encoding='utf-8'), Path(args.job).read_text(encoding='utf-8'))
    print('Keyword match:', result['score'], '%')
    print('Matched:', ', '.join(result['matched']))
    print('Missing:', ', '.join(result['missing']))
