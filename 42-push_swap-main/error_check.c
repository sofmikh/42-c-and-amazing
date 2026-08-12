/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   error_check.c                                      :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: smikhail  <smikhail@student.42madrid.co    +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/12/22 13:43:19 by smikhail          #+#    #+#             */
/*   Updated: 2025/12/22 16:26:54 by smikhail         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "push_swap.h"

// check arguments are integers

// check do not exceed the integerlimits

// presence of duplicates

void	ft_error_exit(void)
{
	write(2, "Error\n", 6);
	exit(EXIT_FAILURE);
}

// vamos a querer que devuelva un 1 o un 0
int	check_valid_int(char *str)
{
	int	i;

	i = 0;
	if (str[i] == '-' || str[i] == '+')
		i++;
	if (!str[i])
		return (0);
	while (str[i])
	{
		if (str[i] < '0' || str[i] > '9')
			return (0);
		i++;
	}
	return (1);
}

// check in atoi or make it part of check_valid_int
void	check_int_limits(long c)
{
	if (c > INT_MAX || c < INT_MIN)
		ft_error_exit();
}

// check duplicates when you already have the nodes
// check if the new value is already in the stack
void	check_duplicates(t_list *stack, int value)
{
	while (stack)
	{
		if (stack->value == value)
			ft_error_exit();
		stack = stack->next;
	}
}
