"""LazyCharme (Evans, Ch. 11.4) as a Python 3 study aid.
Changes from charme_python3.py: operands become Thunks (delayed evaluation) and
force_eval is used where a real value is needed.  Run the demo:  python3 lazycharme_python3.py
"""
import charme_python3 as ch
from charme_python3 import (Environment, Procedure, parse, is_primitive_procedure,
                            is_primitive, eval_primitive, is_if, is_definition,
                            is_name, is_lambda, is_application, eval_definition,
                            eval_name, eval_lambda, make_global_env)

class Thunk:
    def __init__(self, expr, env):
        self._expr, self._env, self._evaluated = expr, env, False
    def value(self):
        if not self._evaluated:                      # first time: do the delayed work
            self._value = force_eval(self._expr, self._env)
            self._evaluated = True                   # remember (memoize) the answer
        return self._value

def is_thunk(x): return isinstance(x, Thunk)

def force_eval(expr, env):
    val = meval(expr, env)
    return val.value() if is_thunk(val) else val

def eval_if(expr, env):
    if force_eval(expr[1], env) != False:            # predicate must be a real value
        return meval(expr[2], env)
    return meval(expr[3], env)

def eval_application(expr, env):
    ops = [Thunk(sub, env) for sub in expr[1:]]      # LAZY: wrap operands, don't evaluate
    return mapply(force_eval(expr[0], env), ops)     # only the operator is evaluated now

def mapply(proc, operands):
    if is_primitive_procedure(proc):                 # primitives need real values
        return proc([o.value() if is_thunk(o) else o for o in operands])
    newenv = Environment(proc.getEnvironment())
    for name, op in zip(proc.getParams(), operands): # parameters hold THUNKS
        newenv.add_variable(name, op)
    return meval(proc.getBody(), newenv)

def meval(expr, env):
    if is_thunk(expr): return expr
    if is_primitive(expr): return eval_primitive(expr)
    if is_if(expr): return eval_if(expr, env)
    if is_definition(expr): return eval_definition(expr, env)
    if is_name(expr): return eval_name(expr, env)
    if is_lambda(expr): return eval_lambda(expr, env)
    if is_application(expr): return eval_application(expr, env)
    raise ValueError('Unknown expression: %s' % (expr,))

def run(genv, src):
    out = None
    for e in parse(src):
        out = force_eval(e, genv)
    return out

if __name__ == '__main__':
    g = make_global_env()
    for d in ['(define cons (lambda (a b) (lambda (p) (if p a b))))',
              '(define car (lambda (p) (p true)))',
              '(define cdr (lambda (p) (p false)))',
              '(define ints-from (lambda (n) (cons n (ints-from (+ n 1)))))']:
        run(g, d)
    print(run(g, '(car (ints-from 1))'))                       # 1
    print(run(g, '(car (cdr (cdr (cdr (ints-from 1)))))'))     # 4
