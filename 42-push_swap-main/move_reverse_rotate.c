/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   move_reverse_rotate.c                              :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: smikhail  <smikhail@student.42madrid.co    +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/12/22 13:52:21 by smikhail          #+#    #+#             */
/*   Updated: 2025/12/22 13:53:23 by smikhail         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "push_swap.h"

static void	reverse_rotate(t_list **stack)
{
	t_list	*current;
	t_list	*last_node;

	if (!*stack || !(*stack)-> next)
		return ;
	current = *stack;
	while (current -> next -> next != NULL)
		current = current -> next;
	last_node = current -> next;
	current -> next = NULL;
	last_node -> next = *stack;
	*stack = last_node;
}

/*
- rra (reverse rotate a): 
	Shift down all elements of stack a by 1.
	The last element becomes the first one.
*/
void	move_rra(t_list **stack_a)
{
	reverse_rotate(stack_a);
	write(1, "rra\n", 4);
}

/*
- rrb (reverse rotate b): 
	Shift down all elements of stack b by 1. 
	The last element becomes the first one.
*/
void	move_rrb(t_list **stack_b)
{
	reverse_rotate(stack_b);
	write(1, "rrb\n", 4);
}

/*
- rrr : 
	rra and rrb at the same time.
*/
void	move_rrr(t_list **stack_a, t_list **stack_b)
{
	reverse_rotate(stack_a);
	reverse_rotate(stack_b);
	write(1, "rrr\n", 4);
}
