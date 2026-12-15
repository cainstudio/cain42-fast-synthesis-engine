"""Finds a program from examples. Run after building the library."""
from core8 import *
dom = DOMAINS['string_cipher_dev']; ex = [((s,), s[::-1].upper()) for s in ('abc', 'hello', 'Qz', 'word')]
program, info, _ = solve(prep(dom, dom.handwritten_inverses(), None), ex, ('S',), budget=3000)
print('program:', program); print('operations:', info['ops'])
print('on "fresh":', V6.eval_ast(program, ('fresh',), TAB[dom.name].map, dom)[0])
