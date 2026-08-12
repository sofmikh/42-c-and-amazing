/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   get_next_line_bonus.c                              :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: smikhail  <smikhail@student.42madrid.co    +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/11/20 12:23:46 by smikhail          #+#    #+#             */
/*   Updated: 2025/11/23 15:24:08 by smikhail         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "get_next_line_bonus.h"

// principal function, returns a line from fds (files descriptors)
char	*get_next_line(int fd)
{
	static char	*parts[1024];
	char		*buffer;
	char		*line;

	if (fd < 0 || fd > 1023 || BUFFER_SIZE <= 0)
		return (NULL);
	buffer = malloc((BUFFER_SIZE + 1) * sizeof(char));
	if (!buffer)
		return (NULL);
	parts[fd] = part_buffer_add(fd, parts[fd], buffer);
	if (!parts[fd] || parts[fd][0] == '\0')
	{
		free(buffer);
		return (NULL);
	}
	free(buffer);
	line = check_new_line(&parts[fd]);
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
			return (free(part), NULL);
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
	len_part - pos - 1 (length of og part - position '\n' - 1 (bc array)) */
char	*check_new_line(char **part)
{
	int		pos;
	int		len_part;
	char	*rest;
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
		rest = gnl_substr(*part, pos + 1, len_part - pos - 1);
		free(*part);
		*part = rest;
		return (line);
	}
	line = gnl_strdup(*part);
	free(*part);
	*part = NULL;
	return (line);
}
