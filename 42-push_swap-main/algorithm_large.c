/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   algorithm_large.c                                  :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: smikhail  <smikhail@student.42madrid.co    +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/12/22 13:42:30 by smikhail          #+#    #+#             */
/*   Updated: 2025/12/22 16:24:34 by smikhail         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "push_swap.h"

// Search maximum index in stack b
static int	find_max_pos(t_list *stack, int max_index)
{
	int	pos;

	pos = 0;
	while (stack)
	{
		if (stack->index == max_index)
			return (pos);
		pos++;
		stack = stack->next;
	}
	return (-1);
}

// Return everything from stack b to a 
// Find maximum index, and move it to the top, when duing pa it will be at the 
// bottom
static void	push_back_to_a(t_list **stack_a, t_list **stack_b)
{
	int	max_index;
	int	pos;
	int	size_b;

	while (*stack_b)
	{
		size_b = ft_lstsize(*stack_b);
		max_index = size_b - 1;
		pos = find_max_pos(*stack_b, max_index);
		if (pos <= size_b / 2)
		{
			while ((*stack_b)->index != max_index)
				rotate_rb(stack_b);
		}
		else
		{
			while ((*stack_b)->index != max_index)
				move_rrb(stack_b);
		}
		push_a(stack_a, stack_b);
	}
}

//Send from stack a to stack b by chunks
void	sort_large(t_list **stack_a, t_list **stack_b)
{
	int	i;
	int	range;

	i = 0;
	if (ft_lstsize(*stack_a) <= 100)
		range = 15;
	else
		range = 30;
	while (*stack_a)
	{
		if ((*stack_a)->index <= i + range)
		{
			push_b(stack_a, stack_b);
			if ((*stack_b)->index < i)
				rotate_rb(stack_b);
			i++;
		}
		else
		{
			rotate_ra(stack_a);
		}
	}
	push_back_to_a(stack_a, stack_b);
}
