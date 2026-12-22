# -*- coding: utf-8 -*-
"""What the scripts that call Claude share: the model, the effort, the shape of a
request that wants JSON back, and how a reply is read.

Used by translate.py, summarise.py, repair_translations.py, retranscribe.py,
read_letters.py and adjudicate_fixes.py, so that a change of model is made here
and not in six places.
"""
import copy
import json

MODEL = 'claude-opus-5-6'

# Set on every request. Left out, this model works at 'medium'; the scripts ran
# at the earlier model's default, which was 'high'.
EFFORT = 'high'

# If a safety classifier declines a request, the API retries it on the model it
# recommends for that kind of refusal. Live requests only: the Batch API does not
# accept it.
FALLBACK_BETA = 'server-side-fallback-2026-07-01'


def closed(schema):
    """A copy of a JSON schema in the form structured outputs requires: every
    object says it takes no other keys."""
    s = copy.deepcopy(schema)

    def walk(node):
        if isinstance(node, dict):
            if node.get('type') == 'object':
                node['additionalProperties'] = False
            for v in node.values():
                walk(v)
        elif isinstance(node, list):
            for v in node:
                walk(v)

    walk(s)
    return s


def output_config(schema=None, effort=None):
    """`output_config` for a request: the effort, and the schema of the reply."""
    cfg = {'effort': effort or EFFORT}
    if schema is not None:
        cfg['format'] = {'type': 'json_schema', 'schema': closed(schema)}
    return cfg


def stream(client, params):
    """One live request, streamed, with the refusal fallback."""
    with client.beta.messages.stream(betas=[FALLBACK_BETA], fallbacks='default',
                                     **params) as s:
        return s.get_final_message()


def text_of(msg):
    return '\n'.join(b.text for b in msg.content if b.type == 'text').strip()


def answer(msg):
    """(the JSON object, '') from a structured-output reply, or (None, why).

    Only a reply that ended normally is read. One cut off at the output limit,
    refused, or stopped because it would not fit the schema can still hold text
    that looks like the start of an answer.
    """
    if msg.stop_reason != 'end_turn':
        return None, f'stopped early ({msg.stop_reason})'
    texts = [b.text for b in msg.content if b.type == 'text']
    if not texts:
        return None, 'no answer in the reply'
    # the last one: a fallback part-way through leaves unfinished JSON before it
    try:
        got = json.loads(texts[-1])
    except json.JSONDecodeError as e:
        return None, f'the answer is not JSON ({e.msg})'
    if not isinstance(got, dict):
        return None, 'the answer is not a JSON object'
    return got, ''
