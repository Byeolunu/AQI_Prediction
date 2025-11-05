package com.example.eventmanagement.dao.repositories;

import com.example.eventmanagement.dao.entities.Tag;
import org.springframework.data.jpa.repository.JpaRepository;

public interface TagRepository extends JpaRepository<Tag, Long> {
}
