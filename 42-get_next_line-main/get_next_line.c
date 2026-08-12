/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   get_next_line.c                                    :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: smikhail  <smikhail@student.42madrid.co    +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/11/16 16:38:39 by smikhail          #+#    #+#             */
/*   Updated: 2025/11/20 17:39:06 by smikhail         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "get_next_line.h"

// principal function, returns a line from fd (file descriptor)
char	*get_next_line(int fd)
{
	static char	*part;
	char		*buffer;
	char		*line;

	if (fd < 0 || BUFFER_SIZE <= 0)
		return (NULL);
	buffer = malloc((BUFFER_SIZE + 1) * sizeof(char));
	if (!buffer)
		return (NULL);
	part = part_buffer_add(fd, part, buffer);
	if (!part)
	{
		free(buffer);
		return (NULL);
	}
	free(buffer);
	line = check_new_line(&part);
	return (line);
}

// concatenates what we are readding from the fd (buffer) to the part variable
// we concatenate buffer to part, until we find a '\n'
char	*part_buffer_add(int fd, char *part, char *buffer)
{
	int	bytes_read;

	if (!part)
		part = gnl_strdup("");
	bytes_read = 1;
	while (gnl_find_newline(part) == -1 && bytes_read > 0)
	{
		bytes_read = read(fd, buffer, BUFFER_SIZE);
		if (bytes_read < 0)
		{
			free(part);
			return (NULL);
		}
		if (bytes_read == 0)
			break ;
		buffer[bytes_read] = '\0';
		part = gnl_strjoin(part, buffer);
		if (!part)
			return (NULL);
	}
	return (part);
}

/* when the part varible already has a '\n' char, we return the line
from the provided fd by doing a substring from part. 
 - line will start in part[0], and will end in the position where '\n' is found
 - the static var, part, is updated by being a substring from the original part. 
	it will start at the next position from '\n' and at the position 
	len_part - pos - 1 (length of og part - position '\n' - 1 (bc array))
*/
char	*check_new_line(char **part)
{
	int		pos;
	int		len_part;
	char	*part_dup;
	char	*line;

	if (!part || !*part || (*part)[0] == '\0')
	{
		free(*part);
		*part = NULL;
		return (NULL);
	}
	pos = gnl_find_newline(*part);
	if (pos >= 0)
	{
		line = gnl_substr(*part, 0, pos + 1);
		len_part = gnl_strlen(*part);
		part_dup = gnl_substr(*part, pos + 1, len_part - pos - 1);
		free(*part);
		*part = part_dup;
		return (line);
	}
	line = gnl_strdup(*part);
	free(*part);
	*part = NULL;
	return (line);
}
