"""Python 3 port of the Charme interpreter from Evans, Ch. 11 (study aid).
The book's listing is Python 2 style (raw_input, print statement, dict.has_key); this
version runs on Python 3. Names follow the book (tokenize, parse, meval, ...).
Run:  python3 charme_python3.py     then type e.g.  (+ 2 2)   or  quit
"""

# ---------- 11.1 Tokenizer ----------
def tokenize(s):
    current = ''                      # the token being built
    tokens = []
    for c in s:                       # look at every character
        if c.isspace():               # whitespace ends the current token
            if len(current) > 0:
                tokens.append(current)
                current = ''
        elif c in '()':               # parentheses are tokens by themselves
            if len(current) > 0:
                tokens.append(current)
                current = ''
            tokens.append(c)
        else:                         # any other character extends the token
            current = current + c
    if len(current) > 0:              # don't lose a final token
        tokens.append(current)
    return tokens

# ---------- 11.2 Parser (recursive descent) ----------
def parse(s):
    def parse_tokens(tokens, inner):
        res = []
        while len(tokens) > 0:
            current = tokens.pop(0)   # pop(0) removes AND returns the first token
            if current == '(':
                res.append(parse_tokens(tokens, True))   # recurse for a nested expression
            elif current == ')':
                if inner:
                    return res
                else:
                    raise SyntaxError('Unmatched close paren: ' + s)
            else:
                res.append(current)
        if inner:
            raise SyntaxError('Unmatched open paren: ' + s)
        return res
    return parse_tokens(tokenize(s), False)

# ---------- 11.3 Evaluator ----------
class Environment:                    # a frame (dictionary) + a pointer to the parent
    def __init__(self, parent):
        self._parent = parent
        self._frame = {}
    def add_variable(self, name, value):
        self._frame[name] = value
    def lookup_variable(self, name):
        if name in self._frame:
            return self._frame[name]
        elif self._parent:
            return self._parent.lookup_variable(name)
        else:
            raise NameError('Undefined name: %s' % name)

class Procedure:                      # a constructed procedure = params + body + defining env
    def __init__(self, params, body, env):
        self._params, self._body, self._env = params, body, env
    def getParams(self): return self._params
    def getBody(self): return self._body
    def getEnvironment(self): return self._env

def is_special_form(expr, keyword):
    return isinstance(expr, list) and len(expr) > 0 and expr[0] == keyword
def is_number(expr): return isinstance(expr, str) and expr.isdigit()
def is_primitive_procedure(expr): return callable(expr)
def is_primitive(expr): return is_number(expr) or is_primitive_procedure(expr)
def is_if(expr): return is_special_form(expr, 'if')
def is_definition(expr): return is_special_form(expr, 'define')
def is_lambda(expr): return is_special_form(expr, 'lambda')
def is_name(expr): return isinstance(expr, str)
def is_application(expr): return isinstance(expr, list)

def eval_primitive(expr):
    return int(expr) if is_number(expr) else expr
def eval_if(expr, env):
    if meval(expr[1], env) != False:
        return meval(expr[2], env)
    else:
        return meval(expr[3], env)
def eval_definition(expr, env):
    env.add_variable(expr[1], meval(expr[2], env))
def eval_name(expr, env): return env.lookup_variable(expr)
def eval_lambda(expr, env): return Procedure(expr[1], expr[2], env)
def eval_application(expr, env):
    vals = [meval(sub, env) for sub in expr]       # EAGER: evaluate every subexpression
    return mapply(vals[0], vals[1:])

def mapply(proc, operands):
    if is_primitive_procedure(proc):
        return proc(operands)
    elif isinstance(proc, Procedure):
        params = proc.getParams()
        newenv = Environment(proc.getEnvironment())   # parent = DEFINING environment
        if len(params) != len(operands):
            raise TypeError('Parameter length mismatch')
        for i in range(len(params)):
            newenv.add_variable(params[i], operands[i])
        return meval(proc.getBody(), newenv)
    else:
        raise TypeError('Application of non-procedure: %s' % proc)

def meval(expr, env):
    if is_primitive(expr): return eval_primitive(expr)
    elif is_if(expr): return eval_if(expr, env)
    elif is_definition(expr): eval_definition(expr, env)
    elif is_name(expr): return eval_name(expr, env)
    elif is_lambda(expr): return eval_lambda(expr, env)
    elif is_application(expr): return eval_application(expr, env)
    else: raise ValueError('Unknown expression type: ' + str(expr))

def primitive_plus(ops):  return 0 if len(ops) == 0 else ops[0] + primitive_plus(ops[1:])
def primitive_times(ops): return 1 if len(ops) == 0 else ops[0] * primitive_times(ops[1:])
def primitive_minus(ops): return -1 * ops[0] if len(ops) == 1 else ops[0] - ops[1]
def primitive_equals(ops): return ops[0] == ops[1]
def primitive_lessthan(ops): return ops[0] < ops[1]

def make_global_env():
    genv = Environment(None)
    for name, val in [('true', True), ('false', False), ('+', primitive_plus),
                      ('-', primitive_minus), ('*', primitive_times),
                      ('=', primitive_equals), ('<', primitive_lessthan)]:
        genv.add_variable(name, val)
    return genv

def evalLoop():
    genv = make_global_env()
    while True:
        inv = input('Charme> ')
        if inv == 'quit': break
        for expr in parse(inv):
            print(str(meval(expr, genv)))

if __name__ == '__main__':
    evalLoop()
