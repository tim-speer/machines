class DFA:
  def __init__(self, states, 
                     alphabet, 
                     start_state, 
                     accept_states,
                     transition_func):
    self.__states = states
    self.__alphabet = alphabet
    self.__start_state = start_state
    self.__accept_states = accept_states
    self.__transition_func = transition_func
