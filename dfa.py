class DFA:

  def __init__(self, num_states):
    self.__states = ['q' + str(i) for i in range(num_states)]
    self.__alphabet = ['0', '1']
    self.__start_state = 'q0'
    self.__accept_states = self.load_accept_states()
    self.__transition_func = self.load_transition_func()

  def load_accept_states(self):
    accept_states = []
    for state in self.__states:
      ans = input(f'Make {state} an accept state (y/n): ')
      if ans.upper() == 'Y':
        accept_states.append(state)

    return accept_states

  def load_transition_func(self):
    transition_func = {}
    for state in self.__states:
      for char in self.__alphabet:
        while True:
          ans = input(f'Transition Function on ({state}, {char}) = ')
          if ans in self.__states:
            transition_func[(state, char)] = ans
            break
          print(f'Invalid input, must enter a valid state')

    return transition_func
