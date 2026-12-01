# 2015 Day 7: Some Assembly Required

## Overview

Little Bobby's circuit consists of named wires connected by 16-bit unsigned bitwise logic gates (`AND`, `OR`, `LSHIFT`, `RSHIFT`, `NOT`) and direct signal/wire assignments. Each wire receives a signal from exactly one source, forming a directed acyclic graph (DAG) of dependencies.

## Part 1

Parse each instruction line (`<expr> -> <target>`) into a mapping from wire name to expression tokens. To determine the signal on wire `a`, evaluate tokens recursively with memoization (`functools.lru_cache`):

- Numeric literals evaluate directly to `int(token) & 0xFFFF`.
- Wire references recursively evaluate their defining expression (direct assignment, unary `NOT`, or binary `AND`, `OR`, `LSHIFT`, `RSHIFT`), masking every result with `0xFFFF` to keep values in the 16-bit unsigned range `0..65535`.

Memoization guarantees each wire is evaluated at most once in linear time relative to the circuit size.

- **Answer:** `956`

## Part 2

After computing the initial signal on wire `a`, override wire `b`'s definition in the circuit with that constant signal (`956`) and re-evaluate wire `a` using a fresh memoization cache so all other wires reset.

- **Answer:** `40149`
