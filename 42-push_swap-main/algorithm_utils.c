/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   algorithm_utils.c                                  :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: smikhail  <smikhail@student.42madrid.co    +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/12/22 13:43:07 by smikhail          #+#    #+#             */
/*   Updated: 2025/12/22 16:00:41 by smikhail         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "push_swap.h"

// we find the minimum index through the nodes with index -1
static t_list	*get_next_min(t_list **stack)
{
	t_list	*head;
	t_list	*min;
	int		has_min;

	min = NULL;
	has_min = 0;
	head = *stack;
	while (head)
	{
		if ((head->index == -1) && (!has_min || head->value < min->value))
		{
			min = head;
			has_min = 1;
		}
		head = head->next;
	}
	return (min);
}

//Asigns indice to nodes. Go through the stack N times for N nodes
//by each round we assign the minimum value the next index
void	index_stack(t_list **stack)
{
	t_list	*head;
	int		index;

	index = 0;
	head = get_next_min(stack);
	while (head)
	{
		head->index = index++;
		head = get_next_min(stack);
	}
}

// Gets the position of a speidied index
int	get_position(t_list *stack, int index_to_find)
{
	int	pos;

	pos = 0;
	while (stack)
	{
		if (stack->index == index_to_find)
			return (pos);
		pos++;
		stack = stack->next;
	}
	return (-1);
}

/*
For moving the index to the top of the stack, we will do the following:
- if the index is in the inferior half, we will use RRA
- if the index is in the top half, we will use RA
*/
void	move_to_top(t_list **stack_a, int index_to_find)
{
	int	pos;
	int	size;

	size = ft_lstsize(*stack_a);
	pos = get_position(*stack_a, index_to_find);
	if (pos == 0)
		return ;
	if (pos <= size / 2)
	{
		while ((*stack_a)->index != index_to_find)
			rotate_ra(stack_a);
	}
	else
	{
		while ((*stack_a)->index != index_to_find)
			move_rra(stack_a);
	}
}
