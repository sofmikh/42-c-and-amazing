/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   move_swap.c                                        :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: smikhail  <smikhail@student.42madrid.co    +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/12/22 13:55:10 by smikhail          #+#    #+#             */
/*   Updated: 2025/12/22 13:55:42 by smikhail         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "push_swap.h"

static void	swap(t_list **stack)
{
	t_list	*first;
	t_list	*second;

	if (!*stack || !(*stack)-> next)
		return ;
	first = *stack;
	second = first -> next;
	first -> next = second -> next;
	second -> next = first;
	*stack = second;
}

/*
- sa (swap a): 
	Swap the first 2 elements at the top of stack a. 
	Do nothing if there is only one element or none.
*/
void	swap_a(t_list **stack_a)
{
	swap(stack_a);
	write(1, "sa\n", 3);
}

/*
- sb (swap b): 
	Swap the first 2 elements at the top of stack b. 
	Do nothing if there is only one element or none.
*/
void	swap_b(t_list **stack_b)
{
	swap(stack_b);
	write(1, "sb\n", 3);
}

/*
- ss : 
	sa and sb at the same time.
*/
void	swap_both(t_list **stack_a, t_list **stack_b)
{
	swap(stack_a);
	swap(stack_b);
	write(1, "ss\n", 3);
}
