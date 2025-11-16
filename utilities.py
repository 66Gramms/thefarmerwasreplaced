def harvest_safe():
	if can_harvest():
		harvest()
		
def is_even(n):
	return n % 2 == 0