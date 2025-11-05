package com.example.eventmanagement.dao.repositories;

import com.example.eventmanagement.dao.entities.Event;
import org.springframework.data.jpa.repository.JpaRepository;

public interface EventRepository extends JpaRepository<Event, Long> {
}
