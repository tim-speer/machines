class DFA:
  def __init__(self, num_states):
    self.__states = set(['q' + str(i) for i in range(num_states)])
    self.__alphabet = set(['0', '1'])
    self.__start_state = 'q0'
    self.__accept_states = self.get_accept_states()
    self.__transition_func = None

  def get_accept_states(self):
    accept_states = []
    for state in self.__states:
      ans = input(f'Make {state} an accept state (y/n): ')
      if ans.upper() == 'Y':
        accept_states.append(state)

    return accept_states
