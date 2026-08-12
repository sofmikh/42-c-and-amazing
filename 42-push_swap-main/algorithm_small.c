/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   algorithm_small.c                                  :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: smikhail  <smikhail@student.42madrid.co    +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/12/22 13:42:57 by smikhail          #+#    #+#             */
/*   Updated: 2025/12/22 16:26:47 by smikhail         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "push_swap.h"

void	sort_three(t_list **stack_a)
{
	t_list	*head;
	int		max_index;

	if (ft_is_sorted(*stack_a))
		return ;
	head = *stack_a;
	max_index = head->index;
	if (head->next->index > max_index)
		max_index = head->next->index;
	if (head->next->next->index > max_index)
		max_index = head->next->next->index;
	if ((*stack_a)->index == max_index)
		rotate_ra(stack_a);
	else if ((*stack_a)->next->index == max_index)
		move_rra(stack_a);
	if ((*stack_a)->index > (*stack_a)->next->index)
		swap_a(stack_a);
}

/*
Logic:
- the index 0 and 1 we will be moved to the top ordered, by finding
	each and moving the to stack b with pb
- for the remaining 3 nodes we will apply the sort 3, algorithm
- then we will return the first two nodes to the stack a with pa
- the stack a is fully ordered
*/
void	sort_five(t_list **stack_a, t_list **stack_b)
{
	int	size;
	int	min_index;

	size = ft_lstsize(*stack_a);
	min_index = 0;
	while (size > 3)
	{
		move_to_top(stack_a, min_index);
		push_b(stack_a, stack_b);
		min_index++;
		size--;
	}
	sort_three(stack_a);
	while (*stack_b)
		push_a(stack_a, stack_b);
}
