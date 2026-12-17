"""Validate and edit a portable style profile using JSON on stdin and stdout."""
import argparse
import json
import re
import sys

FORMAT = 'natural-writing/1'
CONTEXTS = ('professional', 'academic', 'social', 'personal', 'creative')
LANGUAGE = re.compile(r'[A-Za-z]{2,3}(?:-[A-Za-z]{4})?(?:-(?:[A-Za-z]{2}|[0-9]{3}))?')
INVALID_RULE = re.compile(r'[\x00-\x1f\x7f-\x9f\u2028\u2029\ud800-\udfff]')


def require_keys(item, fields):
    if not isinstance(item, dict) or item.keys() != fields:
        raise ValueError('Unexpected or missing object fields')


def scope(context, language):
    if context not in CONTEXTS:
        raise ValueError('Invalid context')
    if not isinstance(language, str) or not LANGUAGE.fullmatch(language):
        raise ValueError('Invalid language tag')
    return context, language.lower()


def validate_profile(profile):
    require_keys(profile, {'context', 'language', 'prefer', 'avoid'})
    key = scope(profile['context'], profile['language'])
    for side in ('prefer', 'avoid'):
        rules = profile[side]
        if not isinstance(rules, list) or len(rules) > 16:
            raise ValueError('Each rule list must contain at most 16 strings')
        for rule in rules:
            if (not isinstance(rule, str) or not 1 <= len(rule) <= 160
                    or rule != rule.strip(' ') or INVALID_RULE.search(rule)):
                raise ValueError('Invalid rule text')
        if len(set(rules)) != len(rules):
            raise ValueError('Duplicate rule')
    if set(profile['prefer']).intersection(profile['avoid']):
        raise ValueError('The same rule appears in prefer and avoid')
    return key


def validate(data):
    require_keys(data, {'format', 'profiles'})
    if data['format'] != FORMAT:
        raise ValueError('Unsupported passport format')
    profiles = data['profiles']
    if not isinstance(profiles, list) or len(profiles) > 32:
        raise ValueError('A passport can contain at most 32 profiles')
    index = {}
    for position, profile in enumerate(profiles):
        key = validate_profile(profile)
        if key in index:
            raise ValueError('Duplicate profile for this context and language')
        index[key] = position
    return index


def unique_object(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError('Duplicate JSON field')
    return result


def run(args, data):
    if args.command == 'update':
        require_keys(data, {'passport', 'profile'})
        passport = data['passport']
        index = validate(passport)
        profiles = passport['profiles'].copy()
        profile = data['profile']
        key = validate_profile(profile)
        if key in index:
            profiles[index[key]] = profile
        else:
            profiles.append(profile)
        result = {'format': FORMAT, 'profiles': profiles}
        validate(result)
        return result

    index = validate(data)
    if args.command == 'validate':
        return data
    position = index.get(scope(args.context, args.language))
    if args.command == 'select':
        return data['profiles'][position] if position is not None else None
    if position is None:
        raise ValueError('Profile to remove was not found')
    profiles = data['profiles'].copy()
    del profiles[position]
    return {'format': FORMAT, 'profiles': profiles}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    commands.add_parser('validate', help='Check an explicitly selected passport')
    for name in ('select', 'remove'):
        command = commands.add_parser(name)
        command.add_argument('context', choices=CONTEXTS)
        command.add_argument('language')
        if name == 'remove':
            command.add_argument('--confirm', action='store_true', required=True)
    commands.add_parser('update').add_argument('--confirm', action='store_true', required=True)
    args = parser.parse_args()
    try:
        data = json.load(sys.stdin, object_pairs_hook=unique_object)
        result = run(args, data)
    except (ValueError, RecursionError) as error:
        parser.exit(2, f'{error}\n')
    print(json.dumps(result, ensure_ascii=True))


if __name__ == '__main__':
    main()
