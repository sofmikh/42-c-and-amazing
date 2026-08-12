/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   push_swap.c                                        :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: smikhail  <smikhail@student.42madrid.co    +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/12/22 13:55:49 by smikhail          #+#    #+#             */
/*   Updated: 2025/12/22 16:26:10 by smikhail         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "push_swap.h"

// with this function we wil obtain the result
int	main(int argc, char **argv)
{
	t_list	*stack_a;
	t_list	*stack_b;

	if (argc < 2)
		return (0);
	stack_a = NULL;
	stack_b = NULL;
	ft_init_stack_a(&stack_a, argc, argv);
	if (ft_is_sorted(stack_a))
	{
		ft_lstclear(&stack_a);
		return (0);
	}
	ft_ordering_algorithm(&stack_a, &stack_b);
	ft_lstclear(&stack_a);
	ft_lstclear(&stack_b);
	return (0);
}

//free array if an error occurs in ft_init_stack_a, 
// for example if we couldn't obtain the strings from the split
static void	free_string_array(char **array)
{
	int	i;

	i = 0;
	while (array[i])
	{
		free(array[i]);
		i++;
	}
	free(array);
}

void	ft_init_stack_a(t_list **stack_a, int argc, char **argv)
{
	char	**args;
	int		i;
	long	val;

	i = 0;
	if (argc == 2)
		args = ft_split(argv[1], ' ');
	else
	{
		i = 1;
		args = argv;
	}
	while (args[i])
	{
		if (!check_valid_int(args[i]))
			ft_error_exit();
		val = ft_atoi(args[i]);
		check_int_limits(val);
		check_duplicates(*stack_a, (int)val);
		ft_lstadd_back(stack_a, ft_lstnew((int)val));
		i++;
	}
	if (argc == 2)
		free_string_array(args);
}
