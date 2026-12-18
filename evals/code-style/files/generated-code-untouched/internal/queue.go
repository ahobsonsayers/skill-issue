package jobs

import "fmt"

type Queue struct {
	name string
}

func (q *Queue) GetQueueName() string {
	return q.name
}

func (q *Queue) Rename(name string) error {
	if err := validateName(name); err != nil {
		return fmt.Errorf("rename queue: %w", err)
	}

	q.name = name

	return nil
}
