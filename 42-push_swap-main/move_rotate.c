/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   move_rotate.c                                      :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: smikhail  <smikhail@student.42madrid.co    +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/12/22 13:53:29 by smikhail          #+#    #+#             */
/*   Updated: 2025/12/22 13:55:02 by smikhail         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "push_swap.h"

static void	rotate(t_list **stack)
{
	t_list	*first_node;
	t_list	*last_node;

	if (!*stack || !(*stack)-> next)
		return ;
	first_node = *stack;
	last_node = ft_lstlast_2(*stack);
	*stack = first_node -> next;
	first_node -> next = NULL;
	last_node -> next = first_node;
}

/*
- ra (rotate a): 
	Shift up all elements of stack a by 1.
	The first element becomes the last one.
*/
void	rotate_ra(t_list **stack_a)
{
	rotate(stack_a);
	write(1, "ra\n", 3);
}

/*
- rb (rotate b): 
	Shift up all elements of stack b by 1. 
	The first element becomes the last one.
*/
void	rotate_rb(t_list **stack_b)
{
	rotate(stack_b);
	write(1, "rb\n", 3);
}

/*
- rr : 
	ra and rb at the same time.
*/
void	rotate_rr(t_list **stack_a, t_list **stack_b)
{
	rotate(stack_a);
	rotate(stack_b);
	write(1, "rr\n", 3);
}
