NAME 		= push_swap

CC 			= cc
RM 			= rm -f
CFLAGS 		= -Wall -Werror -Wextra

SRCS = push_swap.c \
       algorithm.c \
       algorithm_large.c \
       algorithm_small.c \
       algorithm_utils.c \
       error_check.c \
       ft_split.c \
       libft_auxiliar_func.c \
       move_push.c \
       move_reverse_rotate.c \
       move_rotate.c \
       move_swap.c \
       stack_management.c \
       utils.c
	
OBJS 		= $(SRCS:.c=.o)

all: 		$(NAME)

$(NAME):	$(OBJS)
		$(CC) $(CFLAGS) -o $(NAME) $(OBJS)

clean:
			$(RM) $(OBJS)

fclean:		clean
			$(RM) $(NAME)

re: 		fclean $(NAME)

.PHONY:		all clean fclean re

.DEFAULT_GOAL = all