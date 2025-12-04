package com.example.eventmanagement.dao.repositories;

import com.example.eventmanagement.dao.entities.User;
import org.springframework.data.jpa.repository.JpaRepository;

public interface UserRepository extends JpaRepository<User, Long> {

}
