package collatzconjecture

import "errors"

func isEven(n int) bool {
	return n%2 == 0
}

func CollatzConjecture(n int) (int, error) {
		if n <= 0 {
			return -1, errors.New("input must be positive interger") 
		}
	if n == 1 {
		return 0, nil
	}
	steps := 0
	current := n

	for current != 1{
		if isEven(current){
			current /= 2
		} else {
			current = current * 3 + 1
		}
		steps++ 
	}
	return steps, nil
}
