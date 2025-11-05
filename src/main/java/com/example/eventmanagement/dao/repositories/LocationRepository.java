package com.example.eventmanagement.dao.repositories;

import com.example.eventmanagement.dao.entities.Location;
import org.springframework.data.jpa.repository.JpaRepository;

public interface LocationRepository extends JpaRepository<Location, Long> {
}
