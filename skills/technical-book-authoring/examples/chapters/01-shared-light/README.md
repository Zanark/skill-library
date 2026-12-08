# Chapter 1 - When two people hold the same light

[Example contents](../../README.md)

The planetarium has a small demonstration spotlight. A presenter can hold its
keyboard switch; an assistant can hold a separate touch switch. The light should
stay on while either person is holding their switch. Releasing one switch must
not cancel the other person's request.

By the end, you can explain why a single on/off flag is insufficient, trace a
set-based ownership model, and identify the lifetime assumption that model
leaves unresolved. You need only the idea of a set: a collection in which
adding the same member twice does not create a duplicate.

## The important state is who is holding, not the last event

Suppose the keyboard sends "pressed" and then the touch switch sends "pressed."
If both events merely set `on = True`, the result looks correct. But when the
keyboard sends "released," `on = False` extinguishes a light still requested
by the assistant. The flag remembers the last command, not the current owners.

Instead, keep a set of active source identities. A press adds its source; a
release removes that source if present. The desired light state is derived:

**The light is on if and only if the set is nonempty.**

![Vertical ownership flow from a source event through the held-source set to the derived light state](../../assets/ownership.svg)

*Figure SP-01. The controller changes ownership first, then derives the output.
The arrows describe information flow, not measured hardware timing. The SVG is
the editable original illustration.*

The controller owns the set. Each switch identifies itself consistently within
one session. The hardware adapter would consume the derived state; this example
does not implement that adapter, delivery acknowledgements or electrical safety.

<a id="sp-q01"></a>
### SP-Q01 - Pause and predict

The keyboard and touch switch are both held. Two duplicate keyboard-release
events arrive. Should the light go out? Try reasoning from the invariant before
continuing. [Read the explained answer](#sp-a01).

<a id="sp-w01"></a>
## SP-W01 - Trace the overlapping holds

Assume serialized events, stable source IDs during this session, no lost events
and an initially empty set. These are explicit model assumptions, not facts
about a browser or physical device.

| Event | Held sources afterward | Derived light |
|---|---|---|
| Keyboard press | keyboard | On |
| Touch press | keyboard, touch | On |
| Keyboard release | touch | On |
| Touch release | empty | Off |

The third row is the point of the design. Removing keyboard does not erase
touch. We do not need a privileged "last switch"; each source owns only its
membership.

Here is the complete executable Python model of those set operations:

```python
held = set()

def press(source):
    held.add(source)
    return bool(held)

def release(source):
    held.discard(source)
    return bool(held)

print(press("keyboard"), press("touch"),
      release("keyboard"), release("touch"))
```

Expected output: `True True True False`. Check both the transitions and the
final empty set, not just whether the script runs.

Set operations are typically efficient lookups under normal hashing assumptions;
this is not a worst-case constant-time or real-time scheduling guarantee.
Memory grows with the number of active source identities. A maximum source
count and input validation would belong to a real controller contract.

## Why a counter is tempting, and where it fails

A count seems smaller: increment on press, decrement on release, light the lamp
when positive. But a repeated press can increment twice for one owner, and an
unexpected release can drive the count below zero. A count discards identity,
making duplicate detection and source-specific cleanup harder.

A set makes duplicate press and release operations idempotent for a source
within this lifetime. It does not repair lost events or define when a source
has disappeared. Those need explicit policy, not optimistic arithmetic.

<a id="sp-r01"></a>
## SP-R01 - Retry when a switch disappears

Keep the keyboard held. The touch switch presses, then disconnects before
sending release. The controller receives a trustworthy session-local
`source_lost("touch")` event.

Define what should happen to the set and light. Then change the condition:
what if keyboard also disappears? Attempt both before
[reading the solution](#sp-ar01).

The retry changes cleanup semantics, not just the spelling of a switch name.
It tests whether ownership is really the model rather than a memorized trace.

## A restart opens a new failure window

The local set is not durable state. After a restart, starting empty is an
explicit reset policy, not proof all external switches were released. A real
adapter may also fail to apply the requested output. Desired state and
confirmed physical state must remain distinct.

<a id="sp-q02"></a>
## SP-Q02 - Debug a late release

A touch source disconnects. A replacement connection reuses the name `touch`
and presses. A delayed release from the old connection then arrives. Why can
the current model incorrectly extinguish the replacement's request, and what
would a responsible extension need to specify?
[Read the explained answer and rubric](#sp-a02).

This connects the simple set to the next subject in a larger book: identity
across lifetimes. We would teach epochs or connection identities before asking
the reader to implement them.

## Answers - make an attempt first

<a id="sp-a01"></a>
### SP-A01 - Duplicate release does not release another owner

The light stays on. Removing keyboard once leaves touch; removing the absent
keyboard again changes nothing. The invariant depends on whether any source
remains, not on how many release messages arrived.

Check by starting with both sources, calling `release("keyboard")` twice, and
confirming the set is exactly `{"touch"}` and both results are true.
[Return to SP-Q01](#sp-q01).

<a id="sp-ar01"></a>
### SP-AR01 - Cleanup belongs to the lost source

Remove touch only. Keyboard remains, so the light remains on. If keyboard is
also lost, removing it leaves an empty set and the desired light becomes off.
Under the stated trust/lifetime assumptions, cleanup can reuse the same
source-specific removal operation.

An untrusted or ambiguously identified loss event cannot safely clear someone
else's membership. Nor does clearing the set prove hardware acknowledged the
new output. [Return to SP-R01](#sp-r01).

<a id="sp-a02"></a>
### SP-A02 - Membership needs the right lifetime

The name is reused across two connections. A set keyed only by that name
cannot distinguish an old release from the new connection's release. A
responsible extension could key by `(source, connection_epoch)` and reject
stale events, or prevent identity reuse until old events cannot arrive.

A good answer names the collision, distinguishes the two lifetimes, defines
identity/cleanup/order rules and tests a delayed old event after a new press.
Several designs can satisfy those requirements. Merely adding a timestamp
without defining ordering/clock assumptions is not enough.

No epoch implementation or distributed delivery guarantee is supplied here.
[Return to SP-Q02](#sp-q02).

## What you can now explain

You can derive the light from active ownership, predict overlapping and
duplicate events, and say exactly why that model needs a lifetime boundary.
That is more useful than remembering "use a set": it tells you when the set
is sufficient and which changed condition requires a new design.

**Sources and limits:** original fictional model and assumptions in this
chapter. No product documentation, measured throughput, physical-device test,
deployment or human learning result is claimed.
