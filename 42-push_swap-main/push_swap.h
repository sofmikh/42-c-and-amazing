/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   push_swap.h                                        :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: smikhail  <smikhail@student.42madrid.co    +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/12/22 14:37:24 by smikhail          #+#    #+#             */
/*   Updated: 2025/12/22 16:27:08 by smikhail         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#ifndef PUSH_SWAP_H
# define PUSH_SWAP_H

# include <stdio.h>
# include <unistd.h>
# include <limits.h>
# include <stdlib.h>

typedef struct s_list
{
	int				value;
	int				index;
	struct s_list	*next;
}					t_list;

// error_check
void	ft_error_exit(void);
int		check_valid_int(char *str);
void	check_int_limits(long c);
void	check_duplicates(t_list *stack, int value);

//libft_auxiliar_func
int		ft_strlen(const char *str);
char	*ft_strdup(const char *s);
char	*ft_substr(char const *s, unsigned int start, size_t len);
long	ft_atoi(const char	*str);

//ft_split
char	**ft_split(char const *s, char c);

//move_push
void	push_a(t_list **stack_a, t_list **stack_b);
void	push_b(t_list **stack_a, t_list **stack_b);

//move_reverse_rotate
void	move_rra(t_list **stack_a);
void	move_rrb(t_list **stack_b);
void	move_rrr(t_list **stack_a, t_list **stack_b);

//move_rotate
void	rotate_ra(t_list **stack_a);
void	rotate_rb(t_list **stack_b);
void	rotate_rr(t_list **stack_a, t_list **stack_b);

//move_swap
void	swap_a(t_list **stack_a);
void	swap_b(t_list **stack_b);
void	swap_both(t_list **stack_a, t_list **stack_b);

//stack_management (nodes)
t_list	*ft_lstnew(int value);
void	ft_lstadd_back(t_list **lst, t_list *new);
void	ft_lstclear(t_list **lst);
int		ft_lstsize(t_list *lst);
t_list	*ft_lstlast_2(t_list *lst);

//push_swap
int		main(int argc, char **argv);
void	ft_init_stack_a(t_list **stack_a, int argc, char **argv);

// algorithm
void	ft_ordering_algorithm(t_list **stack_a, t_list **stack_b);
void	index_stack(t_list **stack);
void	move_to_top(t_list **stack_a, int index_to_find);
void	sort_three(t_list **stack_a);
void	sort_five(t_list **stack_a, t_list **stack_b);
void	sort_large(t_list **stack_a, t_list **stack_b);

// utils
int		ft_is_sorted(t_list *stack);

#endif