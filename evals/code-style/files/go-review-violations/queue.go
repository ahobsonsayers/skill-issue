package jobs

import (
	"context"
	"encoding/json"
	"errors"
	"fmt"
	"regexp"
)

type Status int

const (
	StatusActive Status = iota
	StatusFailed
)

var ErrNotFound = errors.New("Job not found.")

type Job struct {
	ID     string
	Queue  string
	Status Status
	JobUrl string
}

type JobStore interface {
	GetJob(id string) (*Job, error)
	List(ctx context.Context, queue string, limit int, failed bool) ([]Job, error)
}

type Store struct {
	jobs map[string]Job
}

func (s *Store) GetJob(id string) (*Job, error) {
	if job, ok := s.jobs[id]; ok {
		return &job, nil
	}

	return nil, ErrNotFound
}

type Client struct {
	store JobStore
}

func (c *Client) Show(jobID string) error {
	j, err := c.store.GetJob(jobID)
	if err == nil {
		return render(j)
	} else {
		return err
	}
}

func (c *Client) Import(data []byte) error {
	var jobs []Job
	if err := json.Unmarshal(data, &jobs); err != nil {
		return fmt.Errorf("import failed: %v", err)
	}

	for _, j := range jobs {
		validID := regexp.MustCompile(`^JOB-\d+$`)
		if !validID.MatchString(j.ID) {
			continue
		}
	}

	return nil
}

func (c *Client) Report(ctx context.Context, queue string, limit int, failed bool) error {
	return summarize(c.store.List(ctx, queue, limit, failed))
}
