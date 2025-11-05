package com.example.eventmanagement.dao.repositories;

import com.example.eventmanagement.dao.entities.Participation;
import org.springframework.data.jpa.repository.JpaRepository;

public interface ParticipationRepository extends JpaRepository<Participation, Long> {
}
