from collections import deque


def epsilon_closure(nfa, state_set):
    """
    Compute the ε-closure of a set of states in the NFA.
    """
    closure = set(state_set)
    stack = list(state_set)

    while stack:
        current_state = stack.pop()
        if 'epsilon' in nfa[current_state]:
            for next_state in nfa[current_state]['epsilon']:
                if next_state not in closure:
                    closure.add(next_state)
                    stack.append(next_state)

    return closure


def move(nfa, state_set, symbol):
    """
    Compute the set of states reachable from a set of states on a given symbol.
    """
    reachable_states = set()
    for state in state_set:
        print(f"move state : {state}")
        print("symbol in nfa[state] : "+str(nfa[state]))
        input()
        if symbol in nfa[state]:
            reachable_states.update(nfa[state][symbol])
    print(f"reachable_states : {reachable_states}")
    input()
    return reachable_states


def nfa_to_dfa(nfa, initial_state, final_states):
    """
    Convert an NFA to a DFA using the subset construction algorithm.
    """
    # Step 1: Initialize the DFA
    dfa = {}
    dtran = {}
    dstates = []
    marked = set()

    # Initial state of the DFA is the ε-closure of the NFA's initial state
    initial_dfa_state = epsilon_closure(nfa, {initial_state})
    dstates.append(initial_dfa_state)

    # Queue for processing unmarked states
    queue = deque([initial_dfa_state])

    while queue:
        T = queue.popleft()
        print(f"T : {T}")
        input()

        marked.add(frozenset(T))  # Mark the current state

        print(f"marked : {marked}")
        input()

        # Process each input symbol
        for symbol in nfa[initial_state].keys():
            print(f"symbol : {symbol}")
            input()
            if symbol == 'epsilon':
                continue  # Skip ε-transitions

            # Compute U = ε-closure(move(T, symbol))
            U = epsilon_closure(nfa, move(nfa, T, symbol))
            print(f"U : {U}")
            input()

            # Add U to Dstates if it's not already there
            if frozenset(U) not in marked:
                dstates.append(U)
                queue.append(U)
            print(f"marked : {marked}")
            input()

            # Update the transition function
            dtran[(frozenset(T), symbol)] = frozenset(U)
            print(f"dtran : {dtran}")
            input()

    # Determine the final states of the DFA
    dfa_final_states = [
        frozenset(state_set)
        for state_set in dstates
        if any(state in final_states for state in state_set)
    ]

    print(f"dfa final states : {dfa_final_states}")
    input()

    # Construct the DFA
    dfa['states'] = [frozenset(state_set) for state_set in dstates]
    dfa['alphabet'] = set(symbol for state in nfa for symbol in nfa[state] if symbol != 'epsilon')
    dfa['transitions'] = dtran
    dfa['initial_state'] = frozenset(initial_dfa_state)
    dfa['final_states'] = dfa_final_states

    return dfa


# Example usage
if __name__ == "__main__":
    # Define an NFA
    nfa = {
        'q0': {'a': {'q1'}, 'b': {'q2'}, 'epsilon': {'q3'}},
        'q1': {'a': {'q2'}, 'b': {'q0'}},
        'q2': {'b': {'q3'}},
        'q3': {'epsilon': {'q1', 'q2'}}
    }
    initial_state = 'q0'
    final_states = {'q2', 'q3'}

    # Convert NFA to DFA
    dfa = nfa_to_dfa(nfa, initial_state, final_states)

    # Print the resulting DFA
    print("DFA States:", dfa['states'])
    print("DFA Alphabet:", dfa['alphabet'])
    print("DFA Transitions:", dfa['transitions'])
    print("DFA Initial State:", dfa['initial_state'])
    print("DFA Final States:", dfa['final_states'])